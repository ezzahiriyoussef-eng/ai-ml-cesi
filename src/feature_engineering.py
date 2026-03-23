from __future__ import annotations

from typing import Iterable

import numpy as np
import pandas as pd


def _normalize_time_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Convertit toutes les colonnes de dates/heures au format datetime."""
    time_df = df.copy()
    id_col = "Unnamed: 0"
    if id_col not in time_df.columns:
        raise ValueError("La colonne 'Unnamed: 0' est attendue pour l'identifiant employe.")
    time_df = time_df.rename(columns={id_col: "EmployeeID"})
    date_cols = [c for c in time_df.columns if c != "EmployeeID"]
    for col in date_cols:
        time_df[col] = pd.to_datetime(time_df[col], errors="coerce")
    return time_df


def _to_long_minutes(df: pd.DataFrame, value_name: str) -> pd.DataFrame:
    date_cols = [c for c in df.columns if c != "EmployeeID"]
    long_df = df.melt(id_vars=["EmployeeID"], value_vars=date_cols, var_name="date", value_name=value_name)
    long_df[value_name + "_minutes"] = (
        long_df[value_name].dt.hour * 60 + long_df[value_name].dt.minute + long_df[value_name].dt.second / 60.0
    )
    return long_df


def build_time_features(
    in_time_df: pd.DataFrame,
    out_time_df: pd.DataFrame,
    late_arrival_threshold_hour: float = 9.5,
    late_departure_threshold_hour: float = 18.5,
    overtime_threshold_hours: float = 9.0,
) -> pd.DataFrame:
    """
    Construit des features horaires defendables en soutenance.
    Les seuils sont des hypotheses explicites a ajuster selon le contexte RH.
    """
    in_norm = _normalize_time_matrix(in_time_df)
    out_norm = _normalize_time_matrix(out_time_df)

    in_long = _to_long_minutes(in_norm, "in_time")
    out_long = _to_long_minutes(out_norm, "out_time")

    joined = in_long.merge(out_long[["EmployeeID", "date", "out_time", "out_time_minutes"]], on=["EmployeeID", "date"])

    joined["has_in"] = joined["in_time"].notna().astype(int)
    joined["has_out"] = joined["out_time"].notna().astype(int)
    joined["is_complete_day"] = ((joined["has_in"] == 1) & (joined["has_out"] == 1)).astype(int)
    joined["duration_hours"] = (joined["out_time_minutes"] - joined["in_time_minutes"]) / 60.0
    joined.loc[(joined["duration_hours"] < 0) | (joined["duration_hours"] > 16), "duration_hours"] = np.nan

    late_arrival_threshold_min = late_arrival_threshold_hour * 60
    late_departure_threshold_min = late_departure_threshold_hour * 60
    joined["late_arrival"] = (joined["in_time_minutes"] > late_arrival_threshold_min).astype(float)
    joined.loc[joined["has_in"] == 0, "late_arrival"] = np.nan
    joined["late_departure"] = (joined["out_time_minutes"] > late_departure_threshold_min).astype(float)
    joined.loc[joined["has_out"] == 0, "late_departure"] = np.nan
    joined["overtime_estimated"] = (joined["duration_hours"] > overtime_threshold_hours).astype(float)
    joined.loc[joined["duration_hours"].isna(), "overtime_estimated"] = np.nan

    grouped = joined.groupby("EmployeeID", dropna=False)
    features = grouped.agg(
        n_days_observed=("date", "count"),
        n_days_complete=("is_complete_day", "sum"),
        n_days_missing_in=("has_in", lambda x: int((x == 0).sum())),
        n_days_missing_out=("has_out", lambda x: int((x == 0).sum())),
        mean_arrival_hour=("in_time_minutes", lambda x: x.mean() / 60),
        median_arrival_hour=("in_time_minutes", lambda x: x.median() / 60),
        std_arrival_hour=("in_time_minutes", lambda x: x.std() / 60),
        mean_departure_hour=("out_time_minutes", lambda x: x.mean() / 60),
        median_departure_hour=("out_time_minutes", lambda x: x.median() / 60),
        std_departure_hour=("out_time_minutes", lambda x: x.std() / 60),
        late_arrival_rate=("late_arrival", "mean"),
        late_departure_rate=("late_departure", "mean"),
        mean_work_duration_hours=("duration_hours", "mean"),
        std_work_duration_hours=("duration_hours", "std"),
        overtime_rate_estimated=("overtime_estimated", "mean"),
    ).reset_index()

    features["missing_time_rate"] = (
        (features["n_days_missing_in"] + features["n_days_missing_out"]) / (2 * features["n_days_observed"])
    )
    features["schedule_irregularity_score"] = (
        features[["std_arrival_hour", "std_departure_hour", "std_work_duration_hours"]]
        .fillna(0)
        .sum(axis=1)
    )
    return features


def merge_features(base_df: pd.DataFrame, feature_dfs: Iterable[pd.DataFrame]) -> pd.DataFrame:
    out = base_df.copy()
    for feat in feature_dfs:
        out = out.merge(feat, on="EmployeeID", how="left")
    return out
