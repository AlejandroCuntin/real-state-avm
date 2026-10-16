#Central configuration for the AVM project.


from pathlib import Path

#paths (anchored to the project root, work from any working directory)
ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = ROOT / "data" / "raw" / "apartments_raw.csv"
DATA_CLEAN = ROOT / "data" / "clean" / "apartments_clean.csv"
MODEL_DIR = ROOT / "models"
MODEL_PATH = MODEL_DIR / "model.joblib"

#reproducibility
RANDOM_SEED = 42

# model: champion of stage 2 (one-hot + RandomForest, target price_m2)
TARGET = "price_m2"  # euros per square meter
NUM_FEATURES = ["meters", "rooms", "is_opportunity"]
CAT_FEATURES = ["barrio", "distrito_municipio"]
RF_PARAMS = {"n_estimators": 100, "random_state": RANDOM_SEED}

# cross validation 
CV_FOLDS = 5
