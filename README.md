# HCL Project Portfolio

This repository contains data analytics projects developed for the HCL project portfolio.

## Project 3 — Market Basket Analysis

**Domain:** Retail and e-commerce  
**Academic context:** 2nd Year — CSE-AIML  
**Technology:** Python, Oracle SQL, Power BI

Market Basket Analysis identifies products frequently purchased together using transaction-level retail data. The project includes Python basket cleaning and association-rule mining, Oracle SQL self-join queries for independent pair-count verification, automated edge-case tests, KPI documentation, and a Power BI dashboard specification.

- **Project documentation:** [Market Basket Analysis README](market_basket_analysis/README.md)
- **Technical report:** [Project report (Markdown)](market_basket_analysis/docs/PROJECT_REPORT.md) · [PDF report](market_basket_analysis/docs/Market_Basket_Analysis_Project_Report.pdf)
- **KPI definitions:** [KPI methodology](market_basket_analysis/docs/KPI_DEFINITIONS.md)
- **Python implementation:** [run_analysis.py](market_basket_analysis/src/run_analysis.py)
- **Oracle SQL:** [Schema](market_basket_analysis/sql/01_schema.sql) · [Pair analysis](market_basket_analysis/sql/02_pair_analysis.sql)

> **Implementation status:** Source-code scaffold and documentation are committed. Dataset-specific findings, Oracle execution/reconciliation, Power BI PBIX, and test evidence remain to be completed using a selected licensed dataset and an Oracle/Power BI environment. Do not treat planned outputs as measured results.

## Repository structure

    market_basket_analysis/
      data/       # local raw and processed data (excluded by default)
      docs/       # report and KPI definitions
      notebooks/  # exploratory analysis
      powerbi/    # Power BI report and screenshots
      reports/    # generated analytical outputs
      sql/        # Oracle SQL scripts
      src/        # Python implementation
      tests/      # automated tests
