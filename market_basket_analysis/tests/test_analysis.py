import pandas as pd
from src.run_analysis import clean_transactions, build_pair_counts


def test_duplicate_lines_count_once_per_basket():
    raw = pd.DataFrame({
        "TransactionID": ["T1", "T1", "T1", "T2"],
        "ProductID": ["A", "A", "B", "A"],
    })
    clean = clean_transactions(raw)
    assert len(clean) == 3
    pairs = build_pair_counts(clean)
    assert pairs.to_dict("records") == [{"ItemA": "A", "ItemB": "B", "PairCount": 1}]


def test_single_item_basket_creates_no_pair():
    clean = clean_transactions(pd.DataFrame({
        "TransactionID": ["T1", "T2"], "ProductID": ["A", "B"]
    }))
    assert build_pair_counts(clean).empty


def test_pair_count_is_number_of_distinct_baskets():
    clean = clean_transactions(pd.DataFrame({
        "TransactionID": ["T1", "T1", "T2", "T2", "T3"],
        "ProductID": ["A", "B", "A", "B", "A"],
    }))
    pairs = build_pair_counts(clean)
    assert pairs.iloc[0]["PairCount"] == 2


def test_missing_keys_are_removed():
    raw = pd.DataFrame({
        "TransactionID": ["T1", None, "T2", "T3"],
        "ProductID": ["A", "B", None, "C"],
    })
    clean = clean_transactions(raw)
    assert clean.to_dict("records") == [{"TransactionID": "T1", "ProductID": "A"}]
