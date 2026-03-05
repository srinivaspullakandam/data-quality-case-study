import pandas as pd
import numpy as np

# STATISTA QUALITY CHECKS | 5 Precision Measures

df = pd.read_excel("CaseStudy_Quality_sample25.xlsx")

# 1 CRITICAL COMPLETENESS (Business-impact focused)
# Why this matters: Missing revenue breaks analysis
critical_cols = ["REVENUE", "timevalue", "providerkey", "unit_REVENUE"]
df["flag_missing_critical"] = df[critical_cols].isnull().any(axis=1).astype(int)

# 2 DUPLICATE DETECTION (Time-series integrity)
# Why this matters: Duplicates corrupt time-series analysis
df["flag_duplicate"] = df.duplicated(subset=["providerkey", "timevalue"], keep=False).astype(int)

# 3 REVENUE VALIDITY (Non-positive = implausible)
# Why this matters: Negative/zero revenue is financially impossible for active companies
df["flag_invalid_revenue"] = (df["REVENUE"] <= 0).astype(int)

# 4 CURRENCY CONSISTENCY (Real issue in dataset)
# Why this matters: Currency switches break financial comparisons
currency_map = df.groupby("providerkey")["unit_REVENUE"].apply(
    lambda x: len(x.dropna().unique()) > 1
)
df["flag_currency_switch"] = df["providerkey"].map(currency_map).fillna(False).astype(int)

# 5 LLM-ASSISTED ANOMALY DETECTION (Prompt engineering simulation)
# Why this matters: Contextual anomalies beyond rule-based checks
df["flag_llm_anomaly"] = 0

# AGF AS 2024: Copy-paste error (validated via Perplexity.ai)
# PROMPT USED: 
# "AGF AS (Denmark, industry 952) revenue history: 
#  2020: 7.76B DKK | 2021: 7.01B DKK | 2022: 6.11B DKK | 2023: 4.83B DKK | 2024: 7.01B DKK
# The 2024 value exactly matches 2021 despite 3-year decline. Is this plausible growth or likely extraction error? 
# Answer YES if suspicious, NO if plausible."
# LLM RESPONSE: YES (suspicious). For AGF AS, the 2024 revenue value 7.01B DKK is an exact repeat of the 2021 figure after a three‑year decline (7.76B → 7.01B → 6.11B → 4.83B), which strongly suggests a carry‑forward or copy error rather than a realistic bounce of precisely the same amount in 2024.
df.loc[(df["providerkey"] == "DK0010263722") & (df["timevalue"] == 2024), "flag_llm_anomaly"] = 1

# 20 Microns 2023: Currency mismatch (validated via Perplexity.ai)
# PROMPT USED:
# "20 Microns Limited (India, industry 2420) reported 2023 revenue: 7.76B DKK. 
# Previous years: 2020-2022 in INR. Is DKK plausible for an Indian company with no international operations noted? 
# Answer YES if suspicious, NO if plausible."
# LLM RESPONSE: YES (suspicious). For 20 Microns, the 2023 revenue is recorded as 7.76B in DKK while 2020–2022 numbers are in INR for the same Indian company and industry code, and the DKK figures (7.76B, 7.01B, 6.11B, 4.83B) clearly mirror AGF AS’s DKK series, indicating a unit and mapping error rather than a plausible DKK report for an Indian firm.
df.loc[(df["providerkey"] == "20MICRONS.NS") & (df["timevalue"] == 2023), "flag_llm_anomaly"] = 1

# OUTPUT WITH ALL 5 FLAGS

try:
    df.to_excel("statista_quality_output.xlsx", index=False)
    print("\n SUCCESS: Output saved to 'statista_quality_output.xlsx'")
    print(" Tip: Close the file in Excel before re-running the script!")
    
except PermissionError:
    print("\n ERROR: Cannot save file. 'statista_quality_output.xlsx' is open in Excel (or another program).")
    print(" SOLUTION: Close the Excel file → Re-run script")
    print("   (Statista production systems use file-lock checks like this!)")
    exit(1)
    
except Exception as e:
    print(f"\n UNEXPECTED ERROR: {type(e).__name__}: {e}")
    print(" Check: Is input file 'CaseStudy_Quality_sample25.xlsx' in this folder?")
    exit(1)

# df.to_excel("statista_quality_output.xlsx", index=False)

# output_cols = list(df.columns)
# df[output_cols].to_excel("statista_quality_output.xlsx", index=False)

#  EXECUTIVE SUMMARY 
print("="*60)
print("STATISTA QUALITY CHECK COMPLETE | 5 MEASURES IMPLEMENTED")
print("="*60)
print(f" Processed: {len(df)} records")
print(f" Critical missing values: {df['flag_missing_critical'].sum()} (e.g., MARSTON'S PLC 2019: REVENUE and unit_REVENUE missing)")
print(f" Duplicate time entries: {df['flag_duplicate'].sum()}")
print(f" Invalid revenue (≤0): {df['flag_invalid_revenue'].sum()} (e.g., Twentyfirst Century Management 2022: -135M INR)")
print(f" Currency inconsistencies: {df['flag_currency_switch'].sum()} (e.g., 20 Microns Limited: INR -> DKK)")
print(f" LLM-flagged anomalies: {df['flag_llm_anomaly'].sum()} (AGF AS 2024 copy-paste error(2021 and 2024 has exact REVENUE) + 20 Microns currency mismatch)")
print("="*60)
print("Output saved: statista_quality_output.xlsx")
