# 🏭 Manufacturing Equipment Output Predictor

**TNS AIML Training Capstone Project 1** – Group 5 (7)

## Team Members

- **Leader:** Bhoomi Sanjay Jadhav
- Apoorva Pravin Kadam
- Sanskruti Sanjay Kadam
- Rajesh Mahadev Belgaonkar
- Sahil Satish Pawar
- Lucky Rajnath Prajapati
- Shrawani Chandrashekhar Gaonkar

---

## Project Overview

This project predicts **hourly parts production** of manufacturing equipment based on machine parameters. Users can input machine and material details through a **Streamlit frontend**, which interacts with a **FastAPI backend** to return predicted output. The project also visualizes predictions using metrics, progress bars, and charts for better insights.

---

## Features

- Predict parts per hour based on:
  - Machine parameters (temperature, pressure, cycle time, etc.)
  - Operator experience, maintenance, and machine utilization
  - Material type and grade
- Visual output using:
  - Metric display
  - Progress bar
  - Bar chart
- Easy-to-use web interface built with **Streamlit**
- REST API backend powered by **FastAPI**

---

## Backend Setup (FastAPI)

1. Navigate to the backend folder:

   ```bash
   cd backend
   ```

2. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/Mac
   venv\Scripts\activate       # Windows
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the backend server:

   ```bash
   uvicorn main:app --reload
   ```

   The backend will run at: `http://127.0.0.1:8000`

5. Test API (optional):
   ```bash
   curl -X POST "http://127.0.0.1:8000/predict" -H "Content-Type: application/json" -d '{"Injection_Temperature": 215, "Injection_Pressure": 115, ... }'
   ```

---

## Frontend Setup (Streamlit)

1. Navigate to the frontend folder:

   ```bash
   cd frontend
   ```

2. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/Mac
   venv\Scripts\activate       # Windows
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit app:

   ```bash
   streamlit run app.py
   ```

5. The app will open in your browser at:
   ```
   http://localhost:8501
   ```

---

## How to Use

1. Open the Streamlit app in the browser.
2. Fill in machine, material, and operator details.
3. Click **🔮 Predict Output**.
4. View the predicted parts per hour along with progress bar and chart.

---

## Requirements

**Backend (FastAPI)**

- fastapi
- uvicorn
- scikit-learn
- pandas
- numpy

**Frontend (Streamlit)**

- streamlit
- requests
- pandas
- numpy
- matplotlib (optional, for advanced visualizations)

---

## Notes

- Ensure the backend server is running before using the frontend.
- Update `backend_url` in `app.py` if backend runs on a different host or port.
