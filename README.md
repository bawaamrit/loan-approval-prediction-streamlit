# Loan Interest Prediction App

An interactive Machine Learning web application built with **Streamlit** and **Scikit-Learn** that predicts whether a loan application will be interested based on applicant profile and financial details.

## Key Features
- **Interactive Web Interface:** Clean input forms built with Streamlit for entering applicant details (such as age, income, credit history, and loan parameters).
- **Automated Preprocessing Pipeline:** Uses a Scikit-Learn `Pipeline` and `ColumnTransformer` to handle feature scaling and encoding consistently during inference.
- **Real-Time Predictions:** Instant loan status prediction upon submitting applicant inputs.

## Tech Stack
- **Language:** Python
- **Frontend / Deployment:** Streamlit
- **Machine Learning:** Scikit-Learn, Pandas, NumPy
- **Model Serialization:** Joblib / Pickle

## Project Structure
```text
├── project.py          # Streamlit web application
├── model.pkl           # Serialized Scikit-Learn model/pipeline
├── requirements.txt    # Python dependencies
├── .gitignore          # Ignored files and folders
└── README.md           # Project documentation
