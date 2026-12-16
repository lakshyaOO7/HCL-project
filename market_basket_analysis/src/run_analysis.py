"""Market Basket Analysis pipeline: clean baskets, mine rules, export pair metrics."""
from __future__ import annotations

import argparse
from pathlib import Path
import pandas as pd


def clean_transactions(df: pd.DataFrame) -> pd.DataFrame:
    required = {"TransactionID", "ProductID"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    out = df.copy()
    out = out.dropna(subset=["TransactionID", "ProductID"])
    out["TransactionID"] = out["TransactionID"].astype(str).str.strip()
    out["ProductID"] = out["ProductID"].astype(str).str.strip()
    out = out[(out["TransactionID"] != "") & (out["ProductID"] != "")]
    # Basket presence semantics: one occurrence of each item per transaction.
    cols = ["TransactionID", "ProductID"]
    if "ProductName" in out.columns:
        names = out[["ProductID", "ProductName"]].dropna().drop_duplicates("ProductID")
        out = out[cols].drop_duplicates().merge(names, on="ProductID", how="left")
    else:
        out = out[cols].drop_duplicates()
    return out.reset_index(drop=True)


def build_pair_counts(clean: pd.DataFrame) -> pd.DataFrame:
    baskets = clean.groupby("TransactionID")["ProductID"].apply(lambda s: sorted(set(s)))
    counts: dict[tuple[str, str], int] = {}
    for items in baskets:
        for i, item_a in enumerate(items):
            for item_b in items[i + 1:]:
                key = (item_a, item_b)
                counts[key] = counts.get(key, 0) + 1
    rows = [{"ItemA": a, "ItemB": b, "PairCount": n} for (a, b), n in counts.items()]
    return pd.DataFrame(rows, columns=["ItemA", "ItemB", "PairCount"])


def mine_rules(clean: pd.DataFrame, min_support: float, min_confidence: float):
    from mlxtend.frequent_patterns import apriori, association_rules
    basket = pd.crosstab(clean["TransactionID"], clean["ProductID"]).gt(0)
    if basket.empty or basket.shape[1] < 2:
        itemsets = pd.DataFrame(columns=["support", "itemsets"])
        rules = pd.DataFrame(columns=["antecedents", "consequents", "support", "confidence", "lift"])
    else:
        itemsets = apriori(basket, min_support=min_support, use_colnames=True)
        if itemsets.empty or itemsets["itemsets"].map(len).max() < 2:
            rules = pd.DataFrame(columns=["antecedents", "consequents", "support", "confidence", "lift"])
        else:
            rules = association_rules(itemsets, metric="confidence", min_threshold=min_confidence)
            rules = rules[["antecedents", "consequents", "support", "confidence", "lift"]]
    return itemsets, rules


def export_results(clean: pd.DataFrame, outdir: Path, min_support: float, min_confidence: float):
    outdir.mkdir(parents=True, exist_ok=True)
    clean.to_csv(outdir / "cleaned_basket_items.csv", index=False)
    total_baskets = clean["TransactionID"].nunique()
    item_counts = clean.groupby("ProductID")["TransactionID"].nunique().rename("BasketCount").reset_index()
    item_counts.to_csv(outdir / "item_counts.csv", index=False)

    pairs = build_pair_counts(clean)
    if not pairs.empty and total_baskets:
        pairs["Support"] = pairs["PairCount"] / total_baskets
        counts = item_counts.set_index("ProductID")["BasketCount"]
        pairs["Confidence_A_to_B"] = pairs.apply(lambda r: r.PairCount / counts[r.ItemA], axis=1)
        pairs["Confidence_B_to_A"] = pairs.apply(lambda r: r.PairCount / counts[r.ItemB], axis=1)
        pairs["Lift_A_to_B"] = pairs["Confidence_A_to_B"] / pairs["ItemB"].map(lambda x: counts[x] / total_baskets)
        pairs["Lift_B_to_A"] = pairs["Confidence_B_to_A"] / pairs["ItemA"].map(lambda x: counts[x] / total_baskets)
        pairs = pairs.sort_values(["PairCount", "Support", "ItemA", "ItemB"], ascending=[False, False, True, True])
    pairs.to_csv(outdir / "pair_counts.csv", index=False)

    itemsets, rules = mine_rules(clean, min_support, min_confidence)
    itemsets_out = itemsets.copy()
    if not itemsets_out.empty:
        itemsets_out["itemsets"] = itemsets_out["itemsets"].apply(lambda s: " | ".join(sorted(map(str, s))))
    itemsets_out.to_csv(outdir / "frequent_itemsets.csv", index=False)

    rules_out = rules.copy()
    if not rules_out.empty:
        for col in ["antecedents", "consequents"]:
            rules_out[col] = rules_out[col].apply(lambda s: " | ".join(sorted(map(str, s))))
        rules_out = rules_out.sort_values(["lift", "confidence", "support"], ascending=False)
    rules_out.to_csv(outdir / "association_rules.csv", index=False)

    summary = pd.DataFrame([{
        "transactions": total_baskets,
        "unique_products": clean["ProductID"].nunique(),
        "basket_item_rows": len(clean),
        "unique_pairs": len(pairs),
        "min_support": min_support,
        "min_confidence": min_confidence,
    }])
    summary.to_csv(outdir / "run_summary.csv", index=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="data/raw/transactions.csv")
    parser.add_argument("--output-dir", default="reports")
    parser.add_argument("--min-support", type=float, default=0.01)
    parser.add_argument("--min-confidence", type=float, default=0.20)
    args = parser.parse_args()
    if not 0 < args.min_support <= 1 or not 0 <= args.min_confidence <= 1:
        parser.error("Thresholds must be proportions: support in (0,1], confidence in [0,1].")
    raw = pd.read_csv(args.input)
    clean = clean_transactions(raw)
    export_results(clean, Path(args.output_dir), args.min_support, args.min_confidence)
    print(f"Completed: {clean.TransactionID.nunique()} baskets, {clean.ProductID.nunique()} products.")


if __name__ == "__main__":
    main()
