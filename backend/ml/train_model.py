import pandas as pd
import joblib
import mlflow
import mlflow.sklearn
import mlflow.xgboost

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# Models
from sklearn.linear_model import LogisticRegression
from lightgbm import LGBMClassifier
from xgboost import XGBClassifier

# Load dataset
file_path = r"C:\Users\USER\Desktop\final year project\backend\dataset\t20i_ball_by_ball.csv"

df = pd.read_csv(file_path)

print("Dataset Loaded!")

# Encode categorical columns
team_encoder = LabelEncoder()

df["batting_team"] = team_encoder.fit_transform(df["batting_team"])
df["bowling_team"] = team_encoder.fit_transform(df["bowling_team"])

# Features and target
X = df.drop("winner", axis=1)
y = df["winner"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model dictionary
models = {

    "Logistic Regression": LogisticRegression(
        max_iter=1000
    ),

    "LightGBM": LGBMClassifier(
    n_estimators=200,
    learning_rate=0.05,
    max_depth=8,
    random_state=42

    ),

    "XGBoost": XGBClassifier(
        n_estimators=200,
        max_depth=8,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42
    )
}

best_accuracy = 0
best_model = None
best_model_name = ""

# MLflow experiment
mlflow.set_experiment("Cricket Win Prediction Comparison")

# Train all models
for model_name, model in models.items():

    with mlflow.start_run(run_name=model_name):

        print(f"\nTraining {model_name}...")

        # Train
        model.fit(X_train, y_train)

        # Predict
        predictions = model.predict(X_test)

        # Metrics
        accuracy = accuracy_score(y_test, predictions)

        precision = precision_score(y_test, predictions)

        recall = recall_score(y_test, predictions)

        f1 = f1_score(y_test, predictions)

        print(f"Accuracy: {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall: {recall:.4f}")
        print(f"F1 Score: {f1:.4f}")

        # Log metrics
        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_metric("precision", precision)
        mlflow.log_metric("recall", recall)
        mlflow.log_metric("f1_score", f1)

        # Save best model
        if accuracy > best_accuracy:

            best_accuracy = accuracy
            best_model = model
            best_model_name = model_name

# Save best model
model_path = r"C:\Users\USER\Desktop\final year project\backend\ml\saved_models\best_model.pkl"

joblib.dump(best_model, model_path)

# Save encoder
encoder_path = r"C:\Users\USER\Desktop\final year project\backend\ml\saved_models\team_encoder.pkl"

joblib.dump(team_encoder, encoder_path)

print("\n===================================")
print(f"Best Model: {best_model_name}")
print(f"Best Accuracy: {best_accuracy:.4f}")
print("===================================")

print("Best model saved successfully!")