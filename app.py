import streamlit as st
import pandas as pd
import joblib

model = joblib.load("loan_model.pkl")
scaler = joblib.load("scaler.pkl")

st.set_page_config(page_title="CreditWise Loan Approval System", page_icon="🏦")

st.title("🏦 CreditWise Loan Approval System")
st.write("Enter applicant details to predict loan approval.")


applicant_income = st.number_input(
    "Applicant Income",
    min_value=0.0,
    help="Income of the primary applicant."
)
coapplicant_income = st.number_input(
    "Coapplicant Income",
    min_value=0.0,
    help="Income of spouse, parent, or co-borrower."
)
age = st.number_input("Age", min_value=18, max_value=100)
dependents = st.number_input("Dependents", min_value=0, max_value=10)
existing_loans = st.number_input(
    "Existing Loans",
    min_value=0,
    max_value=20,
    help="Number of active loans currently being repaid."
)

savings = st.number_input("Savings", min_value=0.0)
collateral_value = st.number_input(
    "Collateral Value",
    min_value=0.0,
    help="Value of asset pledged against the loan (house, land, car, gold, etc.)"
)
loan_amount = st.number_input("Loan Amount", min_value=0.0)
loan_term = st.number_input("Loan Term (Months)", min_value=1)

education = st.selectbox(
    "Education Level",
    [
        "No Formal Education",
        "School",
        "Intermediate",
        "Bachelor's Degree",
        "Master's Degree",
        "PhD"
    ],
    help="Higher education levels may indicate better employment stability."
)

education_map = {
    "No Formal Education": 0,
    "School": 1,
    "Intermediate": 2,
    "Bachelor's Degree": 3,
    "Master's Degree": 4,
    "PhD": 5
}

education_level = education_map[education]


employment_status = st.selectbox(
"Employment Status",
["Salaried", "Self-employed", "Unemployed"]
)

marital_status = st.selectbox(
"Marital Status",
["Married", "Single"]
)

loan_purpose = st.selectbox(
"Loan Purpose",
["Business", "Car", "Education", "Home", "Personal"]
)

property_area = st.selectbox(
"Property Area",
["Rural", "Semiurban", "Urban"]
)

gender = st.selectbox(
"Gender",
["Female", "Male"]
)


employer_category = st.selectbox(
"Employer Category",
["Government", "MNC", "Private", "Unemployed"]
)

dti_ratio = st.slider(
    "DTI Ratio",
    min_value=0.0,
    max_value=1.0,
    value=0.30,
    step=0.01,
    help="Debt-to-Income Ratio = Total Debt Obligations ÷ Income"
)

with st.expander("What Is DTI Ratio❓"):
    st.info("""
    Debt-to-Income Ratio (DTI) indicates the proportion of income
    already allocated toward debt repayments.

    Formula:
    DTI = Total Debt Obligations ÷ Income

    Example:
    Income = ₹50,000
    Debt Payments = ₹10,000

    DTI = 0.20

    Lower values typically indicate stronger repayment capacity.
    """)



credit_score = st.slider(
    "Credit Score",
    min_value=300,
    max_value=900,
    value=700,
    step=1
)

if st.button("Predict Loan Approval"):
    with st.spinner("Analyzing application..."):
        data = {
            'Applicant_Income': applicant_income,
            'Coapplicant_Income': coapplicant_income,
            'Age': age,
            'Dependents': dependents,
            'Credit_Score': credit_score,
            'Existing_Loans': existing_loans,
            'DTI_Ratio': dti_ratio,
            'Savings': savings,
            'Collateral_Value': collateral_value,
            'Loan_Amount': loan_amount,
            'Loan_Term': loan_term,
            'Education_Level': education_level,
        
            'Employment_Status_Salaried': 1 if employment_status == "Salaried" else 0,
            'Employment_Status_Self-employed': 1 if employment_status == "Self-employed" else 0,
            'Employment_Status_Unemployed': 1 if employment_status == "Unemployed" else 0,
        
            'Marital_Status_Single': 1 if marital_status == "Single" else 0,
        
            'Loan_Purpose_Car': 1 if loan_purpose == "Car" else 0,
            'Loan_Purpose_Education': 1 if loan_purpose == "Education" else 0,
            'Loan_Purpose_Home': 1 if loan_purpose == "Home" else 0,
            'Loan_Purpose_Personal': 1 if loan_purpose == "Personal" else 0,
        
            'Property_Area_Semiurban': 1 if property_area == "Semiurban" else 0,
            'Property_Area_Urban': 1 if property_area == "Urban" else 0,
        
            'Gender_Male': 1 if gender == "Male" else 0,
        
            'Employer_Category_Government': 1 if employer_category == "Government" else 0,
            'Employer_Category_MNC': 1 if employer_category == "MNC" else 0,
            'Employer_Category_Private': 1 if employer_category == "Private" else 0,
            'Employer_Category_Unemployed': 1 if employer_category == "Unemployed" else 0
        }
        
        input_df = pd.DataFrame([data])
        
        scaled_input = scaler.transform(input_df)
        
        prediction = model.predict(scaled_input)[0]
        
        if prediction == 1:
            st.success("✅ Loan Approved")
        else:
            st.error("❌ Loan Rejected")
            
        st.subheader("📋 Application Summary")

        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Income", f"₹{applicant_income:,.0f}")
        
        with col2:
            st.metric("Credit Score", credit_score)
        
        with col3:
            st.metric("Loan Amount", f"₹{loan_amount:,.0f}")
        
        col4, col5 = st.columns(2)
        
        with col4:
            st.metric("Savings", f"₹{savings:,.0f}")
        
        with col5:
            st.metric("DTI Ratio", f"{dti_ratio:.2f}")
        if credit_score >= 750:
            st.success("🟢 Excellent Credit Score")
        elif credit_score >= 650:
            st.warning("🟡 Average Credit Score")
        else:
            st.error("🔴 Poor Credit Score")