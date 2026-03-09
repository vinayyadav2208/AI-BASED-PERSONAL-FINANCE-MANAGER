import streamlit as st
import pandas as pd
import requests
import os

st.set_page_config(
    page_title="AI Finance Manager",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .css-1d391kg {
        background-color: #1e293b;
    }
    h1, h2, h3 {
        color: #1e293b;
        font-family: 'Inter', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    st.sidebar.title("💰 AI Finance Manager")
    st.sidebar.markdown("---")
    
    st.title("Financial Overview")
    
    # Check if models exist
    if not os.path.exists('models/categorizer_model.pkl'):
        st.warning("ML Models not found. Please run the training pipeline first.")
        if st.button("🚀 Train Models Now"):
            with st.spinner("Training models using 20,000+ records..."):
                from ml.train_all import train_all
                train_all()
            st.success("Training complete! Please refresh.")
            st.rerun()

    # KPI Layout
    try:
        response = requests.get("http://localhost:8000/analytics/summary")
        if response.status_code == 200:
            summary = response.json()
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Income", f"₹{summary['total_income']:,.2f}")
            col2.metric("Total Expenses", f"₹{summary['total_expenses']:,.2f}", delta_color="inverse")
            col3.metric("Savings", f"₹{summary['savings']:,.2f}")
            col4.metric("Savings Rate", f"{summary['savings_rate']*100:.1f}%")
    except:
        st.error("Backend API is not running. Please run 'uvicorn api.main:app --reload' in a separate terminal.")

    # Main Visuals
    col_a, col_b = st.columns([2, 1])
    
    with col_a:
        st.subheader("Monthly Spending Trend")
        try:
            res = requests.get("http://localhost:8000/analytics/monthly-trend")
            if res.status_code == 200:
                trend_df = pd.DataFrame(res.json())
                st.bar_chart(trend_df.set_index('date'))
        except:
            st.info("Trend data unavailable.")
            
    with col_b:
        st.subheader("Category Distribution")
        try:
            cat_res = requests.get("http://localhost:8000/analytics/category-breakdown")
            if cat_res.status_code == 200:
                cat_data = cat_res.json()
                cat_df = pd.DataFrame(list(cat_data.items()), columns=['Category', 'Amount'])
                import plotly.express as px
                fig = px.pie(cat_df, values='Amount', names='Category', hole=0.4)
                st.plotly_chart(fig, use_container_width=True)
        except:
            st.info("Category data unavailable.")

if __name__ == "__main__":
    main()
