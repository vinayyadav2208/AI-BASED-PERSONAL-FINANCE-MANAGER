import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split
import joblib
import os
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

def create_lstm_model(input_shape):
    model = Sequential([
        LSTM(50, activation='relu', input_shape=input_shape),
        Dense(1)
    ])
    model.compile(optimizer='adam', loss='mse')
    return model

def train_predictor(df):
    print("Training Expense Predictor...")
    # Aggregate monthly
    df['date'] = pd.to_datetime(df['date'])
    monthly = df.resample('ME', on='date')['amount'].sum().reset_index()
    
    if len(monthly) < 5:
        print("Not enough data for time series prediction. Generating more data...")
        return None

    # Prepare features for regression (lag features)
    monthly['lag_1'] = monthly['amount'].shift(1)
    monthly['lag_2'] = monthly['amount'].shift(2)
    monthly = monthly.dropna()
    
    X = monthly[['lag_1', 'lag_2']].values
    y = monthly['amount'].values
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)
    
    models = {
        'LinearRegression': LinearRegression(),
        'RandomForest': RandomForestRegressor(n_estimators=100, random_state=42),
        'XGBoost': XGBRegressor(random_state=42)
    }
    
    best_model = None
    min_rmse = float('inf')
    results = {}
    
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        results[name] = rmse
        print(f"{name} RMSE: {rmse:.2f}")
        
        if rmse < min_rmse:
            min_rmse = rmse
            best_model = model

    # Simple LSTM (if data permits)
    try:
        X_lstm = X.reshape((X.shape[0], X.shape[1], 1))
        X_train_l, X_test_l, y_train_l, y_test_l = train_test_split(X_lstm, y, test_size=0.2, shuffle=False)
        lstm = create_lstm_model((X_lstm.shape[1], 1))
        lstm.fit(X_train_l, y_train_l, epochs=50, verbose=0)
        y_pred_l = lstm.predict(X_test_l)
        rmse_l = np.sqrt(mean_squared_error(y_test_l, y_pred_l))
        results['LSTM'] = rmse_l
        print(f"LSTM RMSE: {rmse_l:.2f}")
        
        if rmse_l < min_rmse:
            min_rmse = rmse_l
            best_model = lstm
            print("LSTM selected as best model!")
    except Exception as e:
        print(f"LSTM training failed: {e}")

    # Save best model
    os.makedirs('models', exist_ok=True)
    if isinstance(best_model, tf.keras.Model):
        best_model.save('models/predictor_model.h5')
        with open('models/predictor_type.txt', 'w') as f: f.write('lstm')
    else:
        joblib.dump(best_model, 'models/predictor_model.pkl')
        with open('models/predictor_type.txt', 'w') as f: f.write('sklearn')
        
    return results

if __name__ == "__main__":
    from preprocessing import preprocess_data
    df, _, _ = preprocess_data()
    train_predictor(df)
