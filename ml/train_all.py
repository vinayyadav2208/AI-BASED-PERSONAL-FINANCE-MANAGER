import os
import pandas as pd
from preprocessing import preprocess_data
from categorizer import train_categorizer
from predictor import train_predictor
from anomaly import train_anomaly_detector
from clustering import train_clusterer

def train_all():
    print("=== STARTING MASTER TRAINING PIPELINE ===")
    
    if not os.path.exists('data/finance_data.csv'):
        print("Dataset not found. Running data generator...")
        from data_generator import generate_synthetic_data
        generate_synthetic_data()
        
    df, le_cat, le_pay = preprocess_data()
    
    # Train Categorizer
    cat_results = train_categorizer(df)
    
    # Train Predictor
    pred_results = train_predictor(df)
    
    # Train Anomaly Detector
    train_anomaly_detector(df)
    
    # Train Clusterer
    train_clusterer(df)
    
    print("\n=== TRAINING COMPLETE ===")
    print("Categorization Results:", cat_results)
    print("Prediction Results (RMSE):", pred_results)

if __name__ == "__main__":
    train_all()
