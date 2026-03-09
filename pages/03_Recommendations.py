import streamlit as st
import pandas as pd
from ml.recommender import generate_recommendations
import os

st.title("AI Financial Recommendations")

if not os.path.exists('data/finance_data.csv'):
    st.warning("Data not found. Please train models first.")
else:
    df = pd.read_csv('data/finance_data.csv')
    df['date'] = pd.to_datetime(df['date'])
    
    # Filter expenses
    expenses = df[df['is_income'] == False]
    
    recs = generate_recommendations(expenses)
    
    st.subheader("Personalized Insights")
    for r in recs:
        st.info(r)
        
    # Savings Potential Calculator
    st.markdown("---")
    st.subheader("Savings Potential Calculator")
    target_reduction = st.slider("Target Expense Reduction (%)", 0, 50, 15)
    
    monthly_avg = expenses.groupby(expenses['date'].dt.to_period('M'))['amount'].sum().mean()
    potential_savings = monthly_avg * (target_reduction / 100)
    
    st.success(f"By reducing your spending by {target_reduction}%, you can save **₹{potential_savings:,.2f}** per month!")
    st.write(f"This adds up to **₹{potential_savings * 12:,.2f}** per year! 🚀")
