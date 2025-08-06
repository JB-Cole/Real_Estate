import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import joblib
from src.data_cleaning import clean_data
from src.feature_engineering import add_features
from src.model_training import train_model

st.title("Real Estate Price Predictor")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Raw Data")
    st.dataframe(df.head())

    try:
         # Validate required columns
        required_cols = ['price', 'popular', 'property_age', 'recession']
        if not all(col in df.columns for col in required_cols):
            st.error(f"Missing required columns. Expected: {required_cols}")
            st.stop()
            
        # Clean the data
        df_clean = clean_data(df)
        
        # # Add features
        # df_feat = add_features(df_clean)
        # st.subheader("Cleaned Data with new features")
        # st.dataframe(df_feat.head())
        
        # Check if model exists, train if not
        model_path = "model.pkl"
        if not os.path.exists(model_path):
            st.info("Training new model since model.pkl does not exist...")
            model, mse, mae = train_model(df_clean)
            st.success(f"Model trained with MSE: {mse}, MAE: {mae}")
        else:
            model = joblib.load(model_path)
            st.info("Loaded existing model.")

        # Prepare data for prediction
        X = df_clean.drop(columns=["price"])
        predictions = model.predict(X)

        # Display predictions
        st.subheader("Predictions")
        df_clean["Predicted Price"] = predictions
        st.dataframe(df_clean[["Predicted Price"]])
    except Exception as e:
        st.error(f"Error during prediction: {e}")