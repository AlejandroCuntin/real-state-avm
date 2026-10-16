# Model building and evaluation

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import cross_validate

from src.config import CV_FOLDS, RF_PARAMS


def build_model() -> RandomForestRegressor:
    #Algorithm RandomForest
    return RandomForestRegressor(**RF_PARAMS)


def evaluate_cv(X: pd.DataFrame, y: pd.Series, folds: int = CV_FOLDS) -> dict:
    """5-fold CV returning mean and std of each metric"""
    scoring = {
        "MAE": "neg_mean_absolute_error",
        "RMSE": "neg_root_mean_squared_error",
        "R2": "r2",
    }
    res = cross_validate(build_model(), X, y, cv=folds, scoring=scoring)
    return {
        "MAE": (-res["test_MAE"].mean(), res["test_MAE"].std()),
        "RMSE": (-res["test_RMSE"].mean(), res["test_RMSE"].std()),
        "R2": (res["test_R2"].mean(), res["test_R2"].std()),
    }


def metrics(y_true: pd.Series, y_pred: np.ndarray) -> dict:
    """MAE, RMSE, MedAE and MAPE in EUR/m2"""
    err = y_true - y_pred
    return {
        "MAE": mean_absolute_error(y_true, y_pred),
        "RMSE": np.sqrt(mean_squared_error(y_true, y_pred)),
        "MedAE": float(np.median(np.abs(err))),
        "MAPE": float(np.mean(np.abs(err) / y_true) * 100),
    }
