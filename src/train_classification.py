from __future__ import annotations

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline

from src.data_loading import (
    basic_data_quality_report,
    load_employee_survey_data,
    load_general_data,
    load_in_out_data,
    load_manager_survey_data,
    merge_core_datasets,
)
from src.evaluation import evaluate_classifier
from src.feature_engineering import build_time_features, merge_features
from src.modeling import get_classification_models, get_tuning_spaces
from src.preprocessing import build_preprocessor, clean_target_attrition, split_features_target, train_test_split_stratified
from src.utils import models_dir, processed_data_dir, reports_dir


def main() -> None:
    general_df = load_general_data()
    manager_df = load_manager_survey_data()
    employee_df = load_employee_survey_data()
    in_time_df, out_time_df = load_in_out_data()

    merged = merge_core_datasets(general_df, manager_df, employee_df)
    time_features = build_time_features(in_time_df, out_time_df)
    dataset = merge_features(merged, [time_features])
    dataset = clean_target_attrition(dataset)

    # Suppression de colonnes constantes ou identifiants non explicatifs.
    drop_columns = [c for c in ["EmployeeID", "EmployeeCount", "Over18", "StandardHours"] if c in dataset.columns]
    dataset = dataset.drop(columns=drop_columns)

    x, y = split_features_target(dataset)
    x_train, x_test, y_train, y_test = train_test_split_stratified(x, y)

    models = get_classification_models()
    tuning_spaces = get_tuning_spaces()

    baseline_rows = []
    best_model_name = None
    best_recall = -1.0
    best_pipeline = None

    for name, model in models.items():
        preprocessor = build_preprocessor(x_train, scale_numeric=(name in {"logistic_regression", "knn"}))
        pipeline = Pipeline(steps=[("preprocessor", preprocessor), ("model", model)])
        pipeline.fit(x_train, y_train)
        y_pred = pipeline.predict(x_test)
        y_proba = pipeline.predict_proba(x_test)[:, 1] if hasattr(pipeline, "predict_proba") else None
        metrics = evaluate_classifier(y_test, y_pred, y_proba)
        baseline_rows.append({"model": name, **metrics})
        if metrics["recall"] > best_recall:
            best_recall = metrics["recall"]
            best_model_name = name
            best_pipeline = pipeline

    baseline_df = pd.DataFrame(baseline_rows).sort_values(by=["recall", "f1"], ascending=False)

    # Tuning sur le modele baseline le plus pertinent pour le besoin RH (recall de la classe attrition).
    search_space = tuning_spaces[best_model_name]
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    tuned = GridSearchCV(best_pipeline, param_grid=search_space, scoring="recall", cv=cv, n_jobs=-1, refit=True)
    tuned.fit(x_train, y_train)
    tuned_pred = tuned.best_estimator_.predict(x_test)
    tuned_proba = (
        tuned.best_estimator_.predict_proba(x_test)[:, 1] if hasattr(tuned.best_estimator_, "predict_proba") else None
    )
    tuned_metrics = evaluate_classifier(y_test, tuned_pred, tuned_proba)

    processed_data_dir().mkdir(parents=True, exist_ok=True)
    models_dir().mkdir(parents=True, exist_ok=True)
    reports_dir().mkdir(parents=True, exist_ok=True)

    dataset.to_csv(processed_data_dir() / "dataset_modeling.csv", index=False)
    baseline_df.to_csv(reports_dir() / "baseline_metrics.csv", index=False)
    pd.DataFrame([{"model": best_model_name, **tuned_metrics}]).to_csv(reports_dir() / "tuned_metrics.csv", index=False)
    with open(reports_dir() / "gridsearch_best_params.json", "w", encoding="utf-8") as f:
        json.dump(tuned.best_params_, f, indent=2, ensure_ascii=False)
    joblib.dump(tuned.best_estimator_, models_dir() / "attrition_model.joblib")

    quality = basic_data_quality_report(merged)
    quality["missing_ratio"].to_csv(reports_dir() / "missing_ratio_core.csv")
    quality["constant_columns"].to_csv(reports_dir() / "constant_columns_core.csv", index=False)

    print("Entraînement terminé.")
    print(f"Modèle de base retenu avant tuning: {best_model_name}")
    print(f"Recall test (après tuning): {tuned_metrics['recall']:.4f}")
    print(f"Modèle sauvegardé: {models_dir() / 'attrition_model.joblib'}")


if __name__ == "__main__":
    main()
