# Market Basket Analysis

**Project:** 3  
**Domain:** Retail and e-commerce  
**Academic context:** 2nd Year — CSE-AIML  
**Stack:** Python, Oracle SQL, Power BI

## Overview
Discover frequently co-purchased products from transaction-level retail data. The workflow cleans basket lines, mines frequent itemsets and directional association rules, exports ranked pairs, and provides Oracle SQL queries for independent pair-count verification.

## Report
- [Technical report (Markdown)](docs/PROJECT_REPORT.md)
- [Professional PDF report](docs/Market_Basket_Analysis_Project_Report.pdf)

## Dataset
Place a CSV at `data/raw/transactions.csv` (or pass another path to the CLI). Required columns are `TransactionID` and `ProductID`; `ProductName` is optional. Each row represents a transaction-product line. Obtain a retail/grocery dataset from a source whose licence permits your intended use, and record its URL, licence, date accessed, row count and schema here before submission. Raw customer data should not be committed.

## Setup
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python src/run_analysis.py --input data/raw/transactions.csv --output-dir reports --min-support 0.01 --min-confidence 0.20
pytest -q
```
Outputs include cleaned basket lines, item counts, frequent itemsets, directional rules, unordered pair counts, and a reconciliation-ready CSV.

## Metric definitions
- Support(A,B) = distinct baskets containing both A and B / total distinct baskets.
- Confidence(A→B) = Support(A,B) / Support(A).
- Lift(A→B) = Confidence(A→B) / Support(B).
- Pair count counts distinct baskets containing both items; duplicate lines for an item in one basket count once.

## Oracle SQL
Review and adapt `sql/01_schema.sql` and `sql/02_pair_analysis.sql` to your Oracle schema. Load the same cleaned transaction-product rows used by Python. Pair counts should match exactly when basket-presence and filtering rules are identical.

## Power BI
Import `reports/association_rules.csv` and `reports/pair_counts.csv`. Suggested pages: Executive Overview, Item-Pair Analysis, and Rule Explorer. Add slicers only for dimensions available in the dataset. Show pair count with lift to avoid overemphasizing rare associations.

## Validation and integrity
Run `pytest -q`. The tests cover duplicate lines, singleton baskets, pair symmetry, directional confidence, and invalid rows. Do not report acceptance as achieved until actual dataset runs and Oracle reconciliation have been performed. No sample results are represented as real findings.

## Repository deliverables
- `src/`: reproducible Python pipeline
- `sql/`: Oracle DDL and verification queries
- `tests/`: automated edge-case tests
- `docs/`: KPI definitions and report notes
- `reports/`: generated CSV outputs (generated locally; raw/customer data excluded)
- `powerbi/`: save the completed PBIX and genuine screenshots here
- `reports/Market_Basket_Analysis_Project_Report.pdf`: technical report (add after binary upload)

## Limitations
Association indicates co-occurrence, not causation. Thresholds affect the rules discovered. Validate stability and business value with a holdout period or controlled merchandising experiment before operational use.
