import streamlit as st
import joblib
import pandas as pd

# Load Model
model = joblib.load("model.pkl")

# Title
st.title("Loan Interest Rate Prediction System")

st.write("Enter Applicant Details Below")

# Personal Information
age = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=25
)

income = st.number_input(
    "Annual Income",
    min_value=1000,
    max_value=10000000,
    value=50000
)

emp_length = st.number_input(
    "Employment Length (Years)",
    min_value=0.0,
    max_value=50.0,
    value=2.0
)

home_ownership = st.selectbox(
    "Home Ownership",
    ["RENT", "OWN", "MORTGAGE", "OTHER"]
)

# Loan Information
loan_amount = st.number_input(
    "Loan Amount",
    min_value=1000,
    max_value=500000,
    value=50000
)

loan_intent = st.selectbox(
    "Loan Purpose",
    [
        "PERSONAL",
        "EDUCATION",
        "MEDICAL",
        "VENTURE",
        "HOMEIMPROVEMENT",
        "DEBTCONSOLIDATION"
    ]
)

loan_grade = st.selectbox(
    "Loan Grade",
    ["A", "B", "C", "D", "E", "F", "G"]
)

loan_status = st.selectbox(
    "Loan Status",
    [0, 1]
)

# Credit Information
default_history = st.selectbox(
    "Previous Default",
    ["N", "Y"]
)

credit_history = st.number_input(
    "Credit History Length",
    min_value=0,
    max_value=50,
    value=5
)

# Calculated Field
loan_percent_income = loan_amount / income

# Prediction
if st.button("Predict Interest Rate"):

    input_data = pd.DataFrame({
        "person_age": [age],
        "person_income": [income],
        "person_home_ownership": [home_ownership],
        "person_emp_length": [emp_length],
        "loan_intent": [loan_intent],
        "loan_grade": [loan_grade],
        "loan_amnt": [loan_amount],
        "loan_status": [loan_status],
        "loan_percent_income": [loan_percent_income],
        "cb_person_default_on_file": [default_history],
        "cb_person_cred_hist_length": [credit_history]
    })

    prediction = model.predict(input_data)

    st.success(
        f"Predicted Interest Rate: {prediction[0]:.2f}%"
    )

    st.write("Input Data Used:")

    st.dataframe(input_data)


    
