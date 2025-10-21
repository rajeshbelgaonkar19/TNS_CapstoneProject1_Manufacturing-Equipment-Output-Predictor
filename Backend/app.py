# ============================
# FastAPI Backend (app.py)
# ============================

from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import pandas as pd

# Load the trained model
model = joblib.load("../manufacturing_output_model.pkl")

# Initialize FastAPI app
app = FastAPI(
    title="Manufacturing Output Prediction API",
    description="Predicts hourly machine output (Parts_Per_Hour) using machine parameters",
    version="1.0.0"
)

# Define input schema
class InputData(BaseModel):
    Injection_Temperature: float
    Injection_Pressure: float
    Cycle_Time: float
    Cooling_Time: float
    Material_Viscosity: float
    Ambient_Temperature: float
    Machine_Age: float
    Operator_Experience: float
    Maintenance_Hours: int
    Shift: str
    Machine_Type: str
    Material_Grade: str
    Day_of_Week: str
    Temperature_Pressure_Ratio: float
    Total_Cycle_Time: float
    Efficiency_Score: float
    Machine_Utilization: float

@app.get("/")
def home():
    return {"message": "Welcome to the Manufacturing Output Prediction API!"}

@app.post("/predict")
def predict(data: InputData):
    # Convert input to DataFrame
    input_df = pd.DataFrame([data.dict()])

    # Make prediction
    prediction = model.predict(input_df)
    return {"Predicted Parts_Per_Hour": round(float(prediction[0]), 2)}
