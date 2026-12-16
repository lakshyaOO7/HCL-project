# HCL Project Portfolio

This repository contains data analytics projects developed for the HCL project portfolio.

## Project 3 — Market Basket Analysis

**Domain:** Retail and e-commerce  
**Technology:** Python, Oracle SQL, Power BI

Market Basket Analysis identifies products that are frequently purchased together using transaction-level basket data. The implementation is designed to calculate frequent itemsets and association rules, independently validate co-occurrence counts in Oracle SQL, and present findings in Power BI.

### Project contents

See [market_basket_analysis/README.md](market_basket_analysis/README.md) for setup, methodology, execution instructions, validation rules, and deliverables.

> **Status:** Project scaffold and reproducible analysis scripts are being established. Dataset-specific findings, test results, and dashboard screenshots must be populated only after running the pipeline on the selected dataset.

## Repository structure

```
market_basket_analysis/
  data/       # local raw and processed data (not committed by default)
  docs/       # KPI definitions and report notes
  notebooks/  # exploratory analysis
  powerbi/    # Power BI report and screenshots
  reports/    # generated analytical outputs
  sql/        # Oracle SQL scripts
  src/        # Python implementation
  tests/      # automated tests
```
