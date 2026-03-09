import streamlit as st
import requests
import pandas as pd
from datetime import date

st.set_page_config(page_title="Expense Tracker", page_icon="📝")

st.title("Transaction Tracker")

# Add New Transaction Form
with st.expander("➕ Add New Transaction"):
    with st.form("txn_form"):
        col1, col2 = st.columns(2)
        txn_date = col1.date_input("Date", date.today())
        desc = col2.text_input("Description (e.g., Starbucks Coffee)")
        
        col3, col4 = st.columns(2)
        amount = col3.number_input("Amount", min_value=0.0, step=0.01)
        mode = col4.selectbox("Payment Method", ["Cash", "Debit Card", "Credit Card", "UPI", "Bank Transfer"])
        
        is_income = st.checkbox("Is this Income?")
        
        submit = st.form_submit_button("Add Transaction")
        if submit:
            payload = {
                "date": str(txn_date),
                "description": desc,
                "amount": amount,
                "payment_method": mode,
                "is_income": is_income
            }
            res = requests.post("http://localhost:8000/transactions/", json=payload)
            if res.status_code == 200:
                st.success(f"Added! Category: {res.json().get('category')}")
                st.balloons()
            else:
                st.error("Failed to add transaction.")

# Transaction Table
st.subheader("Recent Transactions")
try:
    res = requests.get("http://localhost:8000/transactions/")
    if res.status_code == 200:
        txns = res.json()
        if txns:
            df = pd.DataFrame(txns)
            st.dataframe(df.sort_values(by='date', ascending=False), use_container_width=True)
        else:
            st.write("No transactions yet.")
except:
    st.error("Could not fetch transactions.")
