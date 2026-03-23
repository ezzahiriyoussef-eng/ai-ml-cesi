from __future__ import annotations

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def clean_target_attrition(df: pd.DataFrame, target_col: str = "Attrition") -> pd.DataFrame:
    """Nettoie/encode la cible Attrition en 0/1."""
    out = df.copy()
    if target_col not in out.columns:
        raise ValueError(f"Colonne cible absente: {target_col}")
    mapping = {"yes": 1, "no": 0, "1": 1, "0": 0, 1: 1, 0: 0}
    normalized = out[target_col].astype(str).str.strip().str.lower()
    out[target_col] = normalized.map(mapping)
    out = out.dropna(subset=[target_col]).copy()
    out[target_col] = out[target_col].astype(int)
    return out


def split_features_target(df: pd.DataFrame, target_col: str = "Attrition") -> tuple[pd.DataFrame, pd.Series]:
    x = df.drop(columns=[target_col]).copy()
    y = df[target_col].copy()
    return x, y


def train_test_split_stratified(
    x: pd.DataFrame,
    y: pd.Series,
    test_size: float = 0.2,
    random_state: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    return train_test_split(x, y, test_size=test_size, random_state=random_state, stratify=y)


def build_preprocessor(x: pd.DataFrame, scale_numeric: bool = False) -> ColumnTransformer:
    numeric_features = x.select_dtypes(include=["number", "bool"]).columns.tolist()
    categorical_features = x.select_dtypes(exclude=["number", "bool"]).columns.tolist()

    num_steps = [("imputer", SimpleImputer(strategy="median"))]
    if scale_numeric:
        num_steps.append(("scaler", StandardScaler()))

    numeric_transformer = Pipeline(steps=num_steps)
    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_features),
            ("cat", categorical_transformer, categorical_features),
        ]
    )
    return preprocessor
