from __future__ import annotations

from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier


def get_classification_models(random_state: int = 42) -> dict[str, object]:
    """Modeles de base pour comparer plusieurs familles d'algorithmes."""
    return {
        "logistic_regression": LogisticRegression(max_iter=2000, class_weight="balanced", random_state=random_state),
        "decision_tree": DecisionTreeClassifier(class_weight="balanced", random_state=random_state),
        "random_forest": RandomForestClassifier(
            n_estimators=300,
            class_weight="balanced",
            random_state=random_state,
            n_jobs=-1,
        ),
        "knn": KNeighborsClassifier(n_neighbors=15),
        "gradient_boosting": GradientBoostingClassifier(random_state=random_state),
    }


def get_tuning_spaces(random_state: int = 42) -> dict[str, dict]:
    return {
        "logistic_regression": {
            "model__C": [0.1, 1.0, 5.0],
            "model__penalty": ["l2"],
            "model__solver": ["lbfgs"],
        },
        "decision_tree": {
            "model__max_depth": [3, 5, 8, None],
            "model__min_samples_leaf": [1, 5, 20],
        },
        "random_forest": {
            "model__n_estimators": [200, 400],
            "model__max_depth": [None, 8, 12],
            "model__min_samples_leaf": [1, 3, 8],
        },
        "knn": {
            "model__n_neighbors": [5, 11, 21, 31],
            "model__weights": ["uniform", "distance"],
        },
        "gradient_boosting": {
            "model__n_estimators": [100, 200],
            "model__learning_rate": [0.05, 0.1],
            "model__max_depth": [2, 3],
        },
    }
