# Market Basket Analysis — Technical Project Report

**Project number:** 3  
**Student name:** Lakshya Singh Tomer  
**Roll number:** 2500321530105  
**Branch:** CSE-AIML  
**Academic year:** 2nd Year  
**Domain:** Retail and e-commerce  
**Technology:** Python, Oracle SQL, Power BI  
**Repository:** https://github.com/lakshyaOO7/HCL-project

> **Evidence and integrity note:** This report documents project design, implementation approach, validation requirements and deliverables. No dataset was supplied with the brief, so it does not invent dataset dimensions, top product pairs, KPI values, dashboard screenshots, or test execution outcomes. Populate results only after running the pipeline and Oracle queries against the same licensed dataset.

## Academic submission context
This project is prepared as a second-year CSE-AIML academic project. The report intentionally excludes student-specific identification numbers.

## 1. Project overview
Market Basket Analysis examines transaction-level retail records to identify products that tend to appear together in the same shopping basket. Python is used for data preparation, frequent itemset mining and association rules; Oracle SQL independently calculates item-pair co-occurrence counts; Power BI presents the resulting relationships for business exploration.

## 2. Problem statement
Sales totals alone do not reveal which products are commonly purchased together. Retailers can use basket associations to explore cross-selling, bundle offers, product placement and promotion hypotheses. Association is not causation; recommendations should be validated through controlled business experiments.

## 3. Objectives
- Clean transaction and product identifiers and remove duplicate basket-product rows.
- Build a transaction-level basket representation.
- Generate frequent itemsets and directional association rules.
- Calculate support, confidence and lift.
- Rank the top ten item pairs.
- Independently calculate pair counts using Oracle SQL self-joins.
- Reconcile Python and SQL pair counts across the full eligible pair set.
- Present findings in an interactive Power BI report.

## 4. KPI definitions
Let N be the number of distinct valid baskets.
- **Item support(A):** baskets containing A / N.
- **Pair support(A,B):** baskets containing A and B / N.
- **Confidence(A→B):** pair support(A,B) / item support(A).
- **Confidence(B→A):** pair support(A,B) / item support(B).
- **Lift(A→B):** confidence(A→B) / item support(B).
- **Pair count:** distinct baskets containing both products.

A product is counted at most once per basket. Pair support and pair count are symmetric; directional confidence and lift can differ.

## 5. Dataset and verification
The project accepts a retail or grocery transaction CSV with required columns TransactionID and ProductID; ProductName is optional. Record the dataset source URL, licence, date accessed, schema, row count, date range, missing values and duplicate counts in the final submission. Do not commit personal/customer data or datasets whose licence does not permit redistribution.

## 6. Technology stack
- **Python:** Pandas, mlxtend Apriori/association_rules, pytest.
- **Oracle SQL:** relational basket-item table, self-join pair counting and KPI calculations.
- **Power BI:** executive overview, item-pair analysis, directional rule explorer, slicers and drill-through.
- **GitHub:** version control and reproducible project documentation.

## 7. Implementation
The Python entry point is src/run_analysis.py. It cleans basket-item data, deduplicates product presence per transaction, calculates pair counts and metrics, mines frequent itemsets and exports CSV outputs. Run:

    pip install -r requirements.txt
    python src/run_analysis.py --input data/raw/transactions.csv --output-dir reports --min-support 0.01 --min-confidence 0.20
    pytest -q

Oracle DDL is in sql/01_schema.sql; pair-count and metric queries are in sql/02_pair_analysis.sql. Load the same cleaned transaction-product records used by Python.

## 8. Power BI dashboard specification
1. **Executive Overview:** total baskets, unique products, number of frequent itemsets and valid rules.
2. **Item-Pair Analysis:** top ten item pairs, pair count, support, confidence, lift and pair matrix.
3. **Rule Explorer:** antecedent, consequent, support, confidence and lift with filters.

Only use dimensions present in the actual dataset. Display pair count alongside lift so rare, low-volume associations are not overinterpreted.

## 9. Test cases and acceptance criteria
Tests cover singleton baskets, duplicate lines, repeated pairs across baskets, missing keys and pair uniqueness. Additional integration checks should validate threshold boundaries and directional metrics. Acceptance requires the top ten pairs to include support, confidence and lift, and all Python/Oracle pair counts to agree using identical basket-presence semantics. Record the total pair count compared and mismatch count.

## 10. Results to populate after execution
- Dataset source, licence, row count and transaction count.
- Unique product count and cleaning/exclusion totals.
- Minimum support and confidence thresholds.
- Top ten pairs with support, confidence and lift.
- Python/Oracle pair count comparison and mismatch count.
- Test command, environment, pass/fail output and date.
- Genuine Power BI screenshots and PBIX file location.

## 11. Industry-grade deliverables
Python scripts, Oracle DDL and queries, dataset provenance, cleaning log, association-rule CSV, pair-count CSV, reconciliation output, automated tests, Power BI PBIX, dashboard screenshots, insights summary, README and final PDF report.

## 12. Conclusion
The project establishes a reproducible approach for discovering product associations and verifying item-pair counts independently. Final business findings must be drawn from actual execution, not inferred from the project specification. Future work can include FP-Growth performance comparisons, time-window analysis, rule stability checks and controlled tests of bundle recommendations.
