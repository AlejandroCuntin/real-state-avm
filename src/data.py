# Data loading helpers

import pandas as pd

from src.config import DATA_CLEAN


def load_clean() -> pd.DataFrame:
    """Load the cleaned apartments as a DataFrame."""
    df = pd.read_csv(DATA_CLEAN, sep=";")

    # fail fast if the clean file is broken
    expected = {"price", "meters", "rooms", "price_m2",
                "is_opportunity", "barrio", "distrito_municipio"}
    missing = expected - set(df.columns)
    if missing:
        raise ValueError(f"{DATA_CLEAN.name} is missing columns: {sorted(missing)}")
    if df["price_m2"].isna().any():
        raise ValueError(f"{DATA_CLEAN.name} contains null price_m2 values")

    return df
