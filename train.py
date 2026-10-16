# Train the AVM model and save it to disk.

import joblib

from src.config import MODEL_DIR
from src.data import load_clean
from src.features import build_features
from src.model import build_model, evaluate_cv


def main() -> None:
    df = load_clean()
    X, y = build_features(df)
    print(f"Loaded {len(df)} apartments | features: {X.shape[1]}")

    print("\n5-fold CV:")
    res = evaluate_cv(X, y)
    for name, (mean, std) in res.items():
        print(f"  {name:5s}: {mean:8.2f} +/- {std:.2f}")

    # train on all data so the saved model uses every sample
    model = build_model()
    model.fit(X, y)
    print(f"\nTrained on all {len(X)} apartments")

    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_DIR / "model.joblib")
    print(f"Model saved to {MODEL_DIR / 'model.joblib'}")


if __name__ == "__main__":
    main()
