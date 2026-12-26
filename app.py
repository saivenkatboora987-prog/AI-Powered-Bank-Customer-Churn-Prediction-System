
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
model = joblib.load(BASE / "models/best_churn_model.pkl")
prep = joblib.load(BASE / "models/preprocessor.pkl")

st.set_page_config(page_title="Bank Churn AI", page_icon="🏦", layout="wide")
st.title("🏦 AI Bank Customer Churn Prediction")

with st.form("customer"):
    credit = st.number_input("Credit Score", 300, 850, 650)
    geo = st.selectbox("Geography", ["France", "Germany", "Spain"])
    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.number_input("Age", 18, 100, 35)
    tenure = st.number_input("Tenure", 0, 10, 5)
    balance = st.number_input("Balance", min_value=0.0, value=50000.0)
    products = st.selectbox("Products", [1, 2, 3, 4])
    card = st.selectbox("Credit Card", ["Yes", "No"])
    active = st.selectbox("Active Member", ["Yes", "No"])
    salary = st.number_input("Salary", min_value=0.0, value=60000.0)
    submit = st.form_submit_button("Predict Churn")

if submit:
    cols = ["CreditScore", "Geography", "Gender", "Age", "Tenure", "Balance", "NumOfProducts", "HasCrCard", "IsActiveMember", "EstimatedSalary"]
    data = pd.DataFrame([[credit, geo, gender, age, tenure, balance, products, int(card=="Yes"), int(active=="Yes"), salary]], columns=cols)
    x = prep.transform(data)
    pred, prob = model.predict(x)[0], model.predict_proba(x)[0][1]
    st.metric("Churn Probability", f"{prob:.2%}")
    st.metric("Prediction", "Exited" if pred == 1 else "Stayed")
    st.metric("Risk Level", "High" if prob >= .5 else "Medium" if prob >= .2 else "Low")
