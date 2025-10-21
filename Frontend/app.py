import streamlit as st
import requests

st.set_page_config(page_title="Manufacturing Output Predictor", page_icon="🏭", layout="wide")

st.title("🏭 Manufacturing Equipment Output Prediction")
st.markdown("Predict hourly parts production using machine parameters")

# Backend URL
backend_url = "http://127.0.0.1:8000/predict"

# Input fields
col1, col2, col3 = st.columns(3)

with col1:
    Injection_Temperature = st.number_input("Injection Temperature", min_value=100.0, max_value=300.0, value=215.0)
    Injection_Pressure = st.number_input("Injection Pressure", min_value=80.0, max_value=150.0, value=115.0)
    Cycle_Time = st.number_input("Cycle Time", value=35.0)
    Cooling_Time = st.number_input("Cooling Time", value=12.0)
    Material_Viscosity = st.number_input("Material Viscosity", value=250.0)
    Ambient_Temperature = st.number_input("Ambient Temperature", value=23.0)

with col2:
    Machine_Age = st.number_input("Machine Age (years)", value=5.0)
    Operator_Experience = st.number_input("Operator Experience (years)", value=10.0)
    Maintenance_Hours = st.number_input("Maintenance Hours", value=50)
    Shift = st.selectbox("Shift", ["Day", "Evening", "Night"])
    Machine_Type = st.selectbox("Machine Type", ["Type_A", "Type_B"])
    Material_Grade = st.selectbox("Material Grade", ["Economy", "Standard", "Premium"])

with col3:
    Day_of_Week = st.selectbox("Day of Week", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    Temperature_Pressure_Ratio = st.number_input("Temperature/Pressure Ratio", value=1.85)
    Total_Cycle_Time = st.number_input("Total Cycle Time", value=48.0)
    Efficiency_Score = st.number_input("Efficiency Score", value=0.15)
    Machine_Utilization = st.number_input("Machine Utilization", min_value=0.0, max_value=1.0, value=0.35)

if st.button("🔮 Predict Output"):
    data = {
        "Injection_Temperature": Injection_Temperature,
        "Injection_Pressure": Injection_Pressure,
        "Cycle_Time": Cycle_Time,
        "Cooling_Time": Cooling_Time,
        "Material_Viscosity": Material_Viscosity,
        "Ambient_Temperature": Ambient_Temperature,
        "Machine_Age": Machine_Age,
        "Operator_Experience": Operator_Experience,
        "Maintenance_Hours": Maintenance_Hours,
        "Shift": Shift,
        "Machine_Type": Machine_Type,
        "Material_Grade": Material_Grade,
        "Day_of_Week": Day_of_Week,
        "Temperature_Pressure_Ratio": Temperature_Pressure_Ratio,
        "Total_Cycle_Time": Total_Cycle_Time,
        "Efficiency_Score": Efficiency_Score,
        "Machine_Utilization": Machine_Utilization
    }

    try:
        response = requests.post(backend_url, json=data)
        if response.status_code == 200:
            result = response.json()
            predicted_output = result['Predicted Parts_Per_Hour']

            # Show metric
            st.metric(label="Predicted Parts Per Hour", value=int(predicted_output))

            # Show progress bar (assume 500 is max capacity for example)
            max_capacity = 500
            progress = min(predicted_output / max_capacity, 1.0)
            st.progress(progress)
            
            # Optional: Show simple bar chart for visualization
            st.bar_chart({"Predicted Output": [predicted_output]})

        else:
            st.error("Error: Unable to fetch prediction from API.")
    except Exception as e:
        st.error(f"⚠️ API Connection Error: {e}")
