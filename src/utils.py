from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd


def project_root() -> Path:
    """Retourne la racine du projet."""
    return Path(__file__).resolve().parents[1]


def raw_data_dir() -> Path:
    return project_root() / "data" / "raw"


def processed_data_dir() -> Path:
    path = project_root() / "data" / "processed"
    path.mkdir(parents=True, exist_ok=True)
    return path


def models_dir() -> Path:
    path = project_root() / "models"
    path.mkdir(parents=True, exist_ok=True)
    return path


def reports_dir() -> Path:
    path = project_root() / "reports"
    path.mkdir(parents=True, exist_ok=True)
    return path


def report_missing_columns(df: pd.DataFrame, required_columns: Iterable[str], name: str) -> None:
    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Colonnes manquantes dans {name}: {missing}")
