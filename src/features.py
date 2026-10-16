# Feature building: one-hot encoding of geography

import pandas as pd

from src.config import CAT_FEATURES, NUM_FEATURES


def build_features(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Return X (features) and y (price_m2) ready for the model."""
    y = df["price_m2"]

    # price and price_m2 are excluded on purpose:
    # price = price_m2 * meters, and meters is a feature, so it would be cheating
    X = pd.get_dummies(df[NUM_FEATURES + CAT_FEATURES],
                       columns=CAT_FEATURES, drop_first=True)
    return X, y
