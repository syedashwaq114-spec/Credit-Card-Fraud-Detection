import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Sample training data
data = {
    'Amount': [100, 2000, 150, 3000, 500, 7000],
    'Transaction_Type': [0, 1, 0, 1, 0, 1],
    'Fraud': [0, 1, 0, 1, 0, 1]
}

df = pd.DataFrame(data)

X = df[['Amount', 'Transaction_Type']]
y = df['Fraud']

model = RandomForestClassifier()
model.fit(X, y)

st.title("💳 Credit Card Fraud Detection")

amount = st.number_input("Enter Transaction Amount")

transaction_type = st.selectbox(
    "Transaction Type",
    ["Normal", "Suspicious"]
)

type_value = 0 if transaction_type == "Normal" else 1

if st.button("Predict"):
    prediction = model.predict([[amount, type_value]])

    if prediction[0] == 1:
        st.error("⚠ Fraudulent Transaction Detected!")
    else:
        st.success("✅ Legitimate Transaction")