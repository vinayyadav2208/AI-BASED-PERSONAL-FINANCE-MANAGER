from sklearn.ensemble import IsolationForest
import pandas as pd
import joblib
import os

def train_anomaly_detector(df):
    print("Training Anomaly Detector...")
    # We use amount and category_encoded as features
    X = df[['amount', 'category_encoded']]
    
    model = IsolationForest(contamination=0.01, random_state=42)
    model.fit(X)
    
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/anomaly_detector.pkl')
    print("Anomaly detection model saved.")
    
    # Check anomalies in training data
    df['anomaly_score'] = model.decision_function(X)
    df['is_anomaly'] = model.predict(X)
    # -1 for anomaly, 1 for normal
    anomalies = df[df['is_anomaly'] == -1]
    print(f"Detected {len(anomalies)} potential anomalies in history.")
    
    return model

if __name__ == "__main__":
    from preprocessing import preprocess_data
    df, _, _ = preprocess_data()
    train_anomaly_detector(df)
