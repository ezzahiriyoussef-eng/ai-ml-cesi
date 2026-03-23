from __future__ import annotations

import zipfile
from pathlib import Path

import pandas as pd

from .utils import raw_data_dir, report_missing_columns


GENERAL_FILE = "general_data.csv"
MANAGER_FILE = "manager_survey_data.csv"
EMPLOYEE_FILE = "employee_survey_data.csv"
TIME_ZIP_FILE = "in_out_time.zip"


def _read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, na_values=["NA", "na", "Na", ""])


def load_general_data(base_dir: Path | None = None) -> pd.DataFrame:
    base_dir = base_dir or raw_data_dir()
    df = _read_csv(base_dir / GENERAL_FILE)
    report_missing_columns(df, ["EmployeeID", "Attrition"], GENERAL_FILE)
    return df


def load_manager_survey_data(base_dir: Path | None = None) -> pd.DataFrame:
    base_dir = base_dir or raw_data_dir()
    df = _read_csv(base_dir / MANAGER_FILE)
    report_missing_columns(df, ["EmployeeID", "JobInvolvement", "PerformanceRating"], MANAGER_FILE)
    return df


def load_employee_survey_data(base_dir: Path | None = None) -> pd.DataFrame:
    base_dir = base_dir or raw_data_dir()
    df = _read_csv(base_dir / EMPLOYEE_FILE)
    report_missing_columns(
        df,
        ["EmployeeID", "EnvironmentSatisfaction", "JobSatisfaction", "WorkLifeBalance"],
        EMPLOYEE_FILE,
    )
    return df


def load_in_out_data(base_dir: Path | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Charge les horaires d'entree/sortie depuis in_out_time.zip."""
    base_dir = base_dir or raw_data_dir()
    zip_path = base_dir / TIME_ZIP_FILE
    with zipfile.ZipFile(zip_path) as zf:
        with zf.open("in_time.csv") as f_in:
            in_time = pd.read_csv(f_in, na_values=["NA", "na", "Na", ""])
        with zf.open("out_time.csv") as f_out:
            out_time = pd.read_csv(f_out, na_values=["NA", "na", "Na", ""])
    report_missing_columns(in_time, ["Unnamed: 0"], "in_time.csv")
    report_missing_columns(out_time, ["Unnamed: 0"], "out_time.csv")
    return in_time, out_time


def merge_core_datasets(
    general_df: pd.DataFrame,
    manager_df: pd.DataFrame,
    employee_df: pd.DataFrame,
) -> pd.DataFrame:
    """Fusionne les 3 jeux tabulaires principaux sur EmployeeID."""
    merged = general_df.merge(manager_df, on="EmployeeID", how="left", validate="one_to_one")
    merged = merged.merge(employee_df, on="EmployeeID", how="left", validate="one_to_one")
    return merged


def basic_data_quality_report(df: pd.DataFrame) -> dict[str, pd.DataFrame | int]:
    """Retourne des infos de qualite simples pour audit."""
    duplicate_employee_ids = int(df["EmployeeID"].duplicated().sum()) if "EmployeeID" in df.columns else -1
    missing_ratio = (df.isna().mean().sort_values(ascending=False) * 100).round(2).to_frame("missing_pct")
    constant_columns = [c for c in df.columns if df[c].nunique(dropna=False) <= 1]
    report = {
        "rows": len(df),
        "columns": len(df.columns),
        "duplicate_employee_ids": duplicate_employee_ids,
        "missing_ratio": missing_ratio,
        "constant_columns": pd.DataFrame({"column": constant_columns}),
    }
    return report
