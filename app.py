import streamlit as st
import pandas as pd
import pickle

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# Load model
model = pickle.load(open("model.pkl", "rb"))

# ------------------- CSS -------------------
st.markdown("""
<style>
.header{
    background: linear-gradient(90deg,#0f1e8a,#7b2ff7);
    padding:30px;
    border-radius:20px;
    color:white;
}

.result{
    background:#e8f7ec;
    padding:20px;
    border-radius:20px;
    margin-top:20px;
}

.stButton>button{
    background: linear-gradient(90deg,#7b2ff7,#3b82f6);
    color:white;
    border:none;
    border-radius:12px;
    height:50px;
    width:100%;
    font-size:18px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Sidebar ----------------
st.sidebar.title("📊 Customer Churn Predictor")
st.sidebar.write(
    "Predict whether a telecom customer is likely to leave the service."
)

st.sidebar.markdown("---")
st.sidebar.subheader("Tech Stack")
st.sidebar.write("🐍 Python")
st.sidebar.write("🤖 Scikit-Learn")
st.sidebar.write("🌐 Streamlit")
st.sidebar.write("📊 Pandas & NumPy")

# ---------------- Header ----------------
st.markdown("""
<div class='header'>
<h1>🎯 Customer Churn Prediction</h1>
<h4>Predict whether a customer is likely to leave the telecom service.</h4>
</div>
""", unsafe_allow_html=True)

st.write("")

# ---------------- Inputs ----------------
st.subheader("👤 Enter Customer Details")

col1, col2 = st.columns(2)

with col1:
    senior = st.selectbox(
        "Senior Citizen",
        ["No", "Yes"]
    )

    tenure = st.slider(
        "Tenure (Months)",
        0,
        72,
        12
    )

    monthly = st.number_input(
        "Monthly Charges",
        value=70.0
    )

    total = st.number_input(
        "Total Charges",
        value=500.0
    )

with col2:
    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

    partner = st.selectbox(
        "Partner",
        ["No", "Yes"]
    )

    dependents = st.selectbox(
        "Dependents",
        ["No", "Yes"]
    )

    contract = st.selectbox(
        "Contract Type",
        ["Month-to-month",
         "One year",
         "Two year"]
    )

# ---------------- Prediction ----------------
if st.button("🚀 Predict Churn"):

    data = {
        'SeniorCitizen': 1 if senior == "Yes" else 0,
        'tenure': tenure,
        'MonthlyCharges': monthly,
        'TotalCharges': total,
        'gender_Male': 1 if gender == "Male" else 0,
        'Partner_Yes': 1 if partner == "Yes" else 0,
        'Dependents_Yes': 1 if dependents == "Yes" else 0,
        'PhoneService_Yes': 1,
        'MultipleLines_No phone service': 0,
        'MultipleLines_Yes': 0,
        'InternetService_Fiber optic': 1,
        'InternetService_No': 0,
        'OnlineSecurity_No internet service': 0,
        'OnlineSecurity_Yes': 1,
        'OnlineBackup_No internet service': 0,
        'OnlineBackup_Yes': 1,
        'DeviceProtection_No internet service': 0,
        'DeviceProtection_Yes': 1,
        'TechSupport_No internet service': 0,
        'TechSupport_Yes': 1,
        'StreamingTV_No internet service': 0,
        'StreamingTV_Yes': 1,
        'StreamingMovies_No internet service': 0,
        'StreamingMovies_Yes': 1,
        'Contract_One year':
            1 if contract == "One year" else 0,
        'Contract_Two year':
            1 if contract == "Two year" else 0,
        'PaperlessBilling_Yes': 1,
        'PaymentMethod_Credit card (automatic)': 0,
        'PaymentMethod_Electronic check': 1,
        'PaymentMethod_Mailed check': 0
    }

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]

    if prediction == 1:
        st.error(
            f"⚠️ Customer is likely to churn.\n\n"
            f"Probability: {probability:.2%}"
        )
    else:
        st.success(
            f"✅ Customer is NOT likely to churn.\n\n"
            f"Probability of churn: {probability:.2%}"
        )

# ---------------- Bottom Cards ----------------
st.markdown("---")

c1, c2, c3 = st.columns(3)

with c1:
    st.success(
        "📈 High Accuracy\n\nModel Accuracy: 82.1%"
    )

with c2:
    st.info(
        "🤖 Reliable Model\n\nBuilt using Logistic Regression"
    )

with c3:
    st.warning(
        "⚡ Instant Prediction\n\nGet results in one click"
    )