# ============================
# Capstone Project 1 - Model Training Script
# ============================

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib

# ============================
# 1️⃣ Load dataset
# ============================
df = pd.read_csv("./Data/manufacturing_dataset_1000_samples.csv")

# ============================
# 2️⃣ Handle missing values
# ============================
df["Material_Viscosity"].fillna(df["Material_Viscosity"].mean(), inplace=True)
df["Ambient_Temperature"].fillna(df["Ambient_Temperature"].mean(), inplace=True)
df["Operator_Experience"].fillna(df["Operator_Experience"].mean(), inplace=True)

# ============================
# 3️⃣ Drop unnecessary columns
# ============================
if "Timestamp" in df.columns:
    df.drop(columns=["Timestamp"], inplace=True)

# ============================
# 4️⃣ Separate features and target
# ============================
X = df.drop(columns=["Parts_Per_Hour"])
y = df["Parts_Per_Hour"]

# Identify categorical & numerical columns
categorical_features = ["Shift", "Machine_Type", "Material_Grade", "Day_of_Week"]
numeric_features = [col for col in X.columns if col not in categorical_features]

# ============================
# 5️⃣ Preprocessing pipeline
# ============================
numeric_transformer = StandardScaler()
categorical_transformer = OneHotEncoder(drop="first", handle_unknown="ignore")

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

# ============================
# 6️⃣ Create pipeline with Linear Regression
# ============================
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", LinearRegression())
])

# ============================
# 7️⃣ Split dataset
# ============================
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ============================
# 8️⃣ Train model
# ============================
model.fit(X_train, y_train)

# ============================
# 9️⃣ Predictions and evaluation
# ============================
y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("✅ Model Evaluation Results:")
print(f"R² Score: {r2:.4f}")
print(f"Mean Absolute Error: {mae:.4f}")
print(f"Mean Squared Error: {mse:.4f}")
print(f"Root Mean Squared Error: {rmse:.4f}")

# ============================
# 🔟 Save trained model
# ============================
joblib.dump(model, "manufacturing_output_model.pkl")
print("\n🎉 Model saved successfully as 'manufacturing_output_model.pkl'")
