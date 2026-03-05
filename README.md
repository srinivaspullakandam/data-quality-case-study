Statista Quality Case Study

Implementation of automated data quality checks for financial data validation as part of the Statista Working Student Quality position application.

## Case Study Overview
- Task: Implement automated plausibility checks for company financial data
- Input: Financial data extracted from multiple sources (APIs, web scraping)
- Output: Flagged dataset with 5 precision quality measures

## Implemented Quality Measures
1. Critical Completeness - Missing revenue breaks analysis
2. Duplicate Detection - Time-series integrity
3. Revenue Validity - Non-positive revenue is implausible
4. Currency Consistency - Real issue in the dataset
5. LLM-Assisted Anomaly Detection - Prompt engineering simulation

## How to Run
python
# Install dependencies
pip install pandas numpy

# Run quality checks
python quality-checks.py
