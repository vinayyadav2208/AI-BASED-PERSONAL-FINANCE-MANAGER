import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
import joblib
import os

def preprocess_data(file_path='data/finance_data.csv'):
    df = pd.read_csv(file_path)
    df['date'] = pd.to_datetime(df['date'])
    
    # Feature Engineering
    df['month'] = df['date'].dt.month
    df['year'] = df['date'].dt.year
    df['day_of_week'] = df['date'].dt.dayofweek
    df['is_weekend'] = df['date'].dt.dayofweek.isin([5, 6]).astype(int)
    
    # Filter only expenses for most ML tasks (unless income prediction is requested)
    expenses_df = df[df['is_income'] == False].copy()
    
    # Categorization features
    le_category = LabelEncoder()
    expenses_df['category_encoded'] = le_category.fit_transform(expenses_df['category'])
    
    le_payment = LabelEncoder()
    expenses_df['payment_encoded'] = le_payment.fit_transform(expenses_df['payment_method'])
    
    # Save encoders
    os.makedirs('models', exist_ok=True)
    joblib.dump(le_category, 'models/category_encoder.pkl')
    joblib.dump(le_payment, 'models/payment_encoder.pkl')
    
    return expenses_df, le_category, le_payment

def get_time_series_data(df):
    # Aggregating monthly expenses
    ts_df = df.resample('ME', on='date')['amount'].sum().reset_index()
    ts_df.columns = ['date', 'amount']
    return ts_df

if __name__ == "__main__":
    df, le_cat, le_pay = preprocess_data()
    print("Preprocessing complete.")
    print(df.head())
