
import streamlit as st
import pandas as pd
import joblib

# Load trained model and scaler
model = joblib.load("models/fraud_model.pkl")
scaler = joblib.load("models/scaler.pkl")

# Dashboard title
st.title("Credit Card Fraud Detection")
st.write("Upload a transaction CSV file to detect fraudulent transactions.")

# Upload CSV file
uploaded_file = st.file_uploader(
    "Upload transaction dataset",
    type=["csv"]
)

if uploaded_file is not None:

    # Read uploaded CSV file
    data = pd.read_csv(uploaded_file)

    # Get the exact feature names used during training
    required_columns = list(scaler.feature_names_in_)

    # Check whether all required columns are available
    missing_columns = [
        col for col in required_columns if col not in data.columns
    ]

    if missing_columns:
        st.error("Some required columns are missing:")
        st.write(missing_columns)

    else:
        # Arrange columns in the correct order
        X = data[required_columns]

        # Scale transaction data
        X_scaled = scaler.transform(X)

        # Predict transactions
        predictions = model.predict(X_scaled)

        # Add prediction results
        result = data.copy()

        result["Prediction"] = [
            "Fraud" if value == 1 else "Normal"
            for value in predictions
        ]

        # Display results
        st.subheader("Prediction Results")
        st.dataframe(result)

        # Count transactions
        normal_count = (predictions == 0).sum()
        fraud_count = (predictions == 1).sum()

        st.subheader("Transaction Summary")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Normal Transactions", normal_count)

        with col2:
            st.metric("Fraudulent Transactions", fraud_count)

        # Display fraud percentage
        total = len(predictions)

        if total > 0:
            fraud_percentage = (fraud_count / total) * 100
            st.write(
                f"Fraud Percentage: {fraud_percentage:.2f}%"
            )

        # Download prediction results
        csv = result.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Prediction Results",
            data=csv,
            file_name="fraud_detection_results.csv",
            mime="text/csv"
        )
