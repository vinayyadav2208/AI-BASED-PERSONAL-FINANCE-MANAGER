import streamlit as st
import pandas as pd
import joblib
import os

st.title("Anomaly Detection")
st.markdown("Unusual spending patterns flagged by the **Isolation Forest** AI model.")

if not os.path.exists('models/anomaly_detector.pkl'):
    st.warning("Anomaly detector model not trained.")
else:
    df = pd.read_csv('data/finance_data.csv')
    df['date'] = pd.to_datetime(df['date'])
    expenses = df[df['is_income'] == False].copy()
    
    # Preprocess for model (needs category_encoded)
    le_cat = joblib.load('models/category_encoder.pkl')
    expenses['category_encoded'] = le_cat.transform(expenses['category'])
    
    model = joblib.load('models/anomaly_detector.pkl')
    # Predict anomalies
    X = expenses[['amount', 'category_encoded']]
    expenses['is_anomaly'] = model.predict(X)
    
    anomalies = expenses[expenses['is_anomaly'] == -1]
    
    col1, col2 = st.columns(2)
    col1.metric("Total Transactions", len(expenses))
    col2.metric("Flagged Anomalies", len(anomalies), delta=-len(anomalies), delta_color="inverse")
    
    if not anomalies.empty:
        st.subheader("Flagged Transactions")
        st.dataframe(anomalies[['date', 'description', 'category', 'amount', 'payment_method']].sort_values(by='amount', ascending=False))
        
        import plotly.express as px
        fig = px.scatter(expenses, x='date', y='amount', color='is_anomaly', 
                         title="Spending Anomalies Over Time",
                         labels={'is_anomaly': 'Normal (1) / Anomaly (-1)'})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.success("No significant anomalies detected in your spending! 🎉")
