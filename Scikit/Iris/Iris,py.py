
# ============================================================
# IRIS FLOWER PREDICTION USING CLASSIFICATION ALGORITHMS
# Dataset: Iris.csv
# ============================================================

# Import Libraries
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report
# ============================================================
# Load Dataset
# ============================================================
df = pd.read_csv(r"C:\Users\narah\OneDrive\Desktop\task\Scikit\Iris\Iris (1).csv")
print(df.head())
# Selecting Input Features
X = df[["SepalLengthCm", "SepalWidthCm",
        "PetalLengthCm", "PetalWidthCm"]]
# Target Column
y = df["Species"]
# ============================================================
# Split Dataset
# ============================================================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print("-"*80)
print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)
# ============================================================
# Store Model Performance
# ============================================================
results = []
def evaluate_model(name, model):

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    print("\n" + "-"*60)
    print(name)
    print("Accuracy:", round(accuracy * 100, 2), "%")

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    results.append({
        "Algorithm": name,
        "Accuracy": accuracy
    })

    return model
# ============================================================
# 1. Logistic Regression
# ============================================================
print("\n1. Logistic Regression")
model1 = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)
model1 = evaluate_model("Logistic Regression", model1)
# ============================================================
# 2. Decision Tree Classifier
# ============================================================

print("\n2. Decision Tree Classifier")

model2 = DecisionTreeClassifier(random_state=42)

model2 = evaluate_model("Decision Tree", model2)


# ============================================================
# 3. Random Forest Classifier
# ============================================================

print("\n3. Random Forest Classifier")

model3 = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model3 = evaluate_model("Random Forest", model3)


# ============================================================
# 4. Support Vector Machine
# ============================================================

print("\n4. Support Vector Machine")

model4 = make_pipeline(
    StandardScaler(),
    SVC()
)

model4 = evaluate_model("SVM", model4)


# ============================================================
# Compare All Algorithms
# ============================================================
print("\n" + "="*80)
print("COMPARISON OF ALL CLASSIFICATION ALGORITHMS")
print("="*80)
comparison = pd.DataFrame(results)
comparison = comparison.sort_values(
    by="Accuracy", ascending=False
)
print(comparison.to_string(index=False))
# ============================================================
# Find Best Model
# ============================================================
best_algorithm = comparison.iloc[0]["Algorithm"]
print("\nBest Performing Algorithm:", best_algorithm)
# Map Algorithm Names to Trained Models
models = {
    "Logistic Regression": model1,
    "Decision Tree": model2,
    "Random Forest": model3,
    "SVM": model4
}

best_model = models[best_algorithm]
# ============================================================
# Predict Iris Flower for New Data
# ============================================================
new_flower = pd.DataFrame(
    [[5.1, 3.5, 1.4, 0.2]],
    columns=[
        "SepalLengthCm",
        "SepalWidthCm",
        "PetalLengthCm",
        "PetalWidthCm"
    ]
)

predicted_species = best_model.predict(new_flower)
print("\n" + "="*80)
print("IRIS FLOWER PREDICTION")
print("="*80)
print("Sepal Length: 5.1 cm")
print("Sepal Width: 3.5 cm")
print("Petal Length: 1.4 cm")
print("Petal Width: 0.2 cm")
print("Predicted Flower Species:", predicted_species[0])
print("="*80)
