import streamlit as st
import requests
import joblib
import pandas as pd
import numpy as np
import os

st.title("Expense Prediction")

try:
    # We'll calculate prediction locally for demo simplicity or call an API
    # Here we simulate the logic from predictor.py logic
    if not os.path.exists('models/predictor_model.pkl') and not os.path.exists('models/predictor_model.h5'):
        st.warning("Predictor models not trained.")
    else:
        st.subheader("Next Month Forecast")
        
        # Load data to get recent lag features
        df = pd.read_csv('data/finance_data.csv')
        df['date'] = pd.to_datetime(df['date'])
        monthly = df[df['is_income']==False].resample('ME', on='date')['amount'].sum().reset_index()
        
        last_2_months = monthly['amount'].tail(2).values
        
        model_type = open('models/predictor_type.txt').read()
        
        if model_type == 'sklearn':
            model = joblib.load('models/predictor_model.pkl')
            prediction = model.predict([last_2_months])[0]
        else:
            import tensorflow as tf
            model = tf.keras.models.load_model('models/predictor_model.h5')
            prediction = model.predict(last_2_months.reshape((1, 2, 1)))[0][0]
            
        st.metric("Predicted Expenses for Next Month", f"₹{prediction:,.2f}")
        
        # Analysis
        avg = monthly['amount'].mean()
        diff = prediction - avg
        if diff > 0:
            st.info(f"Your spending is predicted to be ₹{diff:,.2f} higher than your historical average.")
        else:
            st.success(f"Good news! Your spending is predicted to be ₹{abs(diff):,.2f} lower than average.")

        st.line_chart(monthly.set_index('date')['amount'])
except Exception as e:
    st.error(f"Prediction Error: {e}")
