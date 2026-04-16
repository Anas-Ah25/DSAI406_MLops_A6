import mlflow
import mlflow.sklearn
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import sys


def train_model(use_corrupted_data=False):
    """
    Train a model with either clean or corrupted data
    """
    # Load the digits dataset
    digits = load_digits()
    X, y = digits.data, digits.target

    # Optionally corrupt the data to reduce accuracy
    if use_corrupted_data:
        # Corrupt 40% of the labels
        corruption_indices = np.random.choice(
            len(y), size=int(0.4 * len(y)), replace=False
        )
        for idx in corruption_indices:
            y[idx] = np.random.choice([i for i in range(10) if i != y[idx]])

    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Start MLflow run
    with mlflow.start_run() as run:
        # Train model
        clf = RandomForestClassifier(n_estimators=100, random_state=42)
        clf.fit(X_train, y_train)

        # Evaluate model
        y_pred = clf.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)

        # Log to MLflow
        mlflow.log_param("corrupted_data", use_corrupted_data)
        mlflow.log_metric("accuracy", accuracy)
        mlflow.sklearn.log_model(clf, "model")

        print(f"Accuracy: {accuracy}")
        print(f"Run ID: {run.info.run_id}")

        # Save run ID for next job
        with open("model_info.txt", "w") as f:
            f.write(run.info.run_id)

        return accuracy


if __name__ == "__main__":
    # Check if we want low accuracy
    use_corrupted = "--corrupted" in sys.argv
    accuracy = train_model(use_corrupted_data=use_corrupted)
import broken_syntax
