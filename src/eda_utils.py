"""Reusable data-loading, auditing, range-validation, wrangling, and EDA helpers
for the FedEx Logistics (SCMS Delivery History) project.

Author: Suneel Sai
Repository: https://github.com/sunilsai8247/fedex-logistics-scms-eda
"""

from __future__ import annotations

import os
from typing import Iterable, Optional

import numpy as np
import pandas as pd


DEFAULT_CANDIDATE_PATHS = (
    "data/SCMS_Delivery_History_Dataset.csv",
    "../data/SCMS_Delivery_History_Dataset.csv",
    "SCMS_Delivery_History_Dataset.csv",
    "/content/SCMS_Delivery_History_Dataset.csv",
)

DEFAULT_GITHUB_RAW_URL = (
    "https://raw.githubusercontent.com/sunilsai8247/fedex-logistics-scms-eda/"
    "main/data/SCMS_Delivery_History_Dataset.csv"
)

TEXT_PLACEHOLDERS = (
    "N/A",
    "NA",
    "Not Applicable",
    "N/A - From RDC",
    "Pre-PQ Process",
    "Date Not Captured",
    "Weight Captured Separately",
    "Freight Included in Commodity Cost",
    "Invoiced Separately",
)


def load_scms_dataset(
    csv_path: Optional[str] = None,
    candidate_paths: Iterable[str] = DEFAULT_CANDIDATE_PATHS,
    github_raw_url: str = DEFAULT_GITHUB_RAW_URL,
) -> pd.DataFrame:
    """Load the SCMS CSV from local paths or the public GitHub repository."""
    paths_to_try = [csv_path] if csv_path else []
    paths_to_try.extend(candidate_paths)

    for path in paths_to_try:
        if path and os.path.isfile(path):
            return pd.read_csv(path, keep_default_na=True, low_memory=False)

    if github_raw_url:
        try:
            return pd.read_csv(github_raw_url, keep_default_na=True, low_memory=False)
        except Exception:
            pass

    raise FileNotFoundError(
        "Could not locate SCMS_Delivery_History_Dataset.csv. Checked: "
        + ", ".join(p for p in paths_to_try if p)
    )


def audit_data_quality(df: pd.DataFrame) -> pd.DataFrame:
    """Audit true NaNs alongside embedded domain text placeholders and See ASN/DN pointers."""
    records = []
    n_rows = len(df)

    for col in df.columns:
        series = df[col]
        null_count = int(series.isna().sum())
        str_series = series.dropna().astype(str).str.strip()

        placeholder_counts = {}
        for token in TEXT_PLACEHOLDERS:
            count = int((str_series == token).sum())
            if count > 0:
                placeholder_counts[token] = count

        see_asn_count = int(str_series.str.startswith("See ASN").sum())
        see_dn_count = int(str_series.str.startswith("See DN").sum())
        if see_asn_count:
            placeholder_counts["See ASN*"] = see_asn_count
        if see_dn_count:
            placeholder_counts["See DN*"] = see_dn_count

        records.append(
            {
                "Column": col,
                "Dtype": str(series.dtype),
                "Unique_NonNull": int(series.nunique(dropna=True)),
                "True_NaN": null_count,
                "NaN_Pct": round(100.0 * null_count / max(n_rows, 1), 2),
                "Placeholder_Count": sum(placeholder_counts.values()),
                "Placeholder_Breakdown": "; ".join(
                    f"{k}={v}" for k, v in placeholder_counts.items()
                )
                or "-",
            }
        )

    return pd.DataFrame(records)


def parse_mixed_date(series: pd.Series) -> pd.Series:
    """Parse mixed-format date strings cleanly while coercing invalid tokens to NaT."""
    try:
        return pd.to_datetime(series, format="mixed", errors="coerce")
    except (TypeError, ValueError):
        return pd.to_datetime(series, errors="coerce")


def classify_freight_status(value: object) -> str:
    """Classify numeric vs. bundled/consolidated freight billing notes."""
    text = str(value)
    if text == "Freight Included in Commodity Cost":
        return "Included in Commodity"
    if text == "Invoiced Separately":
        return "Invoiced Separately"
    if text.startswith("See ASN") or text.startswith("See DN"):
        return "Consolidated (See ASN/DN)"
    return "Reported Numeric"


def wrangle_scms_data(raw_df: pd.DataFrame) -> pd.DataFrame:
    """Return an analysis-ready copy of the SCMS dataset while preserving raw columns."""
    df = raw_df.copy()

    # Standardize categorical NaNs without discarding shipment records
    df["Shipment Mode"] = df["Shipment Mode"].fillna("Unknown")
    df["Dosage"] = df["Dosage"].fillna("Not Applicable")

    # Parse mixed-format date columns
    for src, dst in {
        "PQ First Sent to Client Date": "PQ_Sent_Date",
        "PO Sent to Vendor Date": "PO_Sent_Date",
        "Scheduled Delivery Date": "Scheduled_Date",
        "Delivered to Client Date": "Delivered_Date",
        "Delivery Recorded Date": "Recorded_Date",
    }.items():
        if src in df.columns:
            df[dst] = parse_mixed_date(df[src])

    # Coerce mixed text/numeric logistics columns cleanly
    df["Weight_kg_num"] = pd.to_numeric(df["Weight (Kilograms)"], errors="coerce")
    df["Freight_USD_num"] = pd.to_numeric(df["Freight Cost (USD)"], errors="coerce")
    df["Freight_Status"] = df["Freight Cost (USD)"].apply(classify_freight_status)

    # Product-group median imputation for missing insurance (raw column retained)
    df["Insurance_Imputed_USD"] = df["Line Item Insurance (USD)"].fillna(
        df.groupby("Product Group")["Line Item Insurance (USD)"].transform("median")
    )
    df["Insurance_Imputed_USD"] = df["Insurance_Imputed_USD"].fillna(
        df["Line Item Insurance (USD)"].median()
    )

    # Feature engineering: SLA performance, lead times, calendar, and unit ratios
    df["Delivery_Delay_Days"] = (df["Delivered_Date"] - df["Scheduled_Date"]).dt.days
    df["Delivery_Status"] = np.where(
        df["Delivery_Delay_Days"] > 0,
        "Delayed",
        np.where(df["Delivery_Delay_Days"] < 0, "Early", "On-Time"),
    )
    df["Is_Delayed"] = (df["Delivery_Delay_Days"] > 0).astype(int)
    df["PO_to_Scheduled_Days"] = (df["Scheduled_Date"] - df["PO_Sent_Date"]).dt.days
    df["Recording_Lag_Days"] = (df["Recorded_Date"] - df["Delivered_Date"]).dt.days
    df["Scheduled_Year"] = df["Scheduled_Date"].dt.year
    df["Scheduled_Quarter"] = "Q" + df["Scheduled_Date"].dt.quarter.astype(str)
    df["Scheduled_Month"] = df["Scheduled_Date"].dt.month
    df["Freight_Per_Kg"] = np.where(
        df["Weight_kg_num"] > 0,
        df["Freight_USD_num"] / df["Weight_kg_num"],
        np.nan,
    )
    df["Insurance_Pct_of_Value"] = np.where(
        df["Line Item Value"] > 0,
        100.0 * df["Line Item Insurance (USD)"] / df["Line Item Value"],
        np.nan,
    )

    return df


def validate_scms_data(df: pd.DataFrame) -> pd.DataFrame:
    """Run strict sanity and range checks so impossible/outlier records are flagged."""
    checks = []

    def _add(name: str, mask: pd.Series, severity: str, note: str) -> None:
        count = int(mask.fillna(False).sum())
        checks.append(
            {
                "Check": name,
                "Flagged_Rows": count,
                "Pct_of_Data": round(100.0 * count / max(len(df), 1), 2),
                "Severity": severity if count > 0 else "PASS",
                "Notes": note,
            }
        )

    _add("Weight < 0 kg", df["Weight_kg_num"] < 0, "ERROR", "Physical impossibility")
    _add("Weight == 0 kg", df["Weight_kg_num"] == 0, "WARN", "Excluded from log plots & Freight/kg")
    _add("Weight > 100,000 kg", df["Weight_kg_num"] > 100_000, "WARN", "Extreme outlier; verify bulk/entry typo")
    _add("Freight Cost < 0 USD", df["Freight_USD_num"] < 0, "ERROR", "Negative freight charge")
    _add("Freight Cost == 0 USD", df["Freight_USD_num"] == 0, "WARN", "Verify free/bundled freight")
    _add("Line Item Value < 0 USD", df["Line Item Value"] < 0, "ERROR", "Negative commodity value")
    _add("Line Item Value == 0 USD", df["Line Item Value"] == 0, "INFO", "Zero-value/ancillary items")
    _add("Insurance < 0 USD", df["Line Item Insurance (USD)"] < 0, "ERROR", "Negative insurance cost")
    _add("Insurance == 0 USD", df["Line Item Insurance (USD)"] == 0, "INFO", "Self-insured or zero-value lines")
    _add("PO Sent > Scheduled Date (neg lead)", df["PO_to_Scheduled_Days"] < 0, "WARN", "Excluded from Q5 lead-time test")
    _add("Recorded < Delivered Date (neg lag)", df["Recording_Lag_Days"] < 0, "WARN", "Administrative entry anomaly")
    _add("Duplicate IDs", df["ID"].duplicated(), "ERROR", "Primary key uniqueness check")
    return pd.DataFrame(checks)


def delivery_performance_table(
    df: pd.DataFrame, group_col: str, min_shipments: int = 1
) -> pd.DataFrame:
    """Summarize volume, on-time/early %, delay %, and average late days per group."""
    grouped = (
        df.groupby(group_col, dropna=False)
        .agg(
            Total_Shipments=("ID", "count"),
            Delayed_Count=("Is_Delayed", "sum"),
            Total_Value_USD=("Line Item Value", "sum"),
        )
        .reset_index()
    )
    grouped = grouped[grouped["Total_Shipments"] >= min_shipments].copy()
    grouped["OnTime_or_Early_Count"] = grouped["Total_Shipments"] - grouped["Delayed_Count"]
    grouped["OnTime_or_Early_Pct"] = (
        100.0 * grouped["OnTime_or_Early_Count"] / grouped["Total_Shipments"]
    ).round(2)
    grouped["Delay_Rate_Pct"] = (
        100.0 * grouped["Delayed_Count"] / grouped["Total_Shipments"]
    ).round(2)

    avg_late = (
        df[df["Is_Delayed"] == 1]
        .groupby(group_col)["Delivery_Delay_Days"]
        .mean()
        .round(1)
        .rename("Avg_Late_Days")
    )
    grouped = grouped.merge(avg_late, on=group_col, how="left")
    return grouped.sort_values(
        by=["Delay_Rate_Pct", "Total_Shipments"], ascending=[False, False]
    )
