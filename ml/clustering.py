from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import pandas as pd
import joblib
import os

def train_clusterer(df):
    print("Training User Behavior Clusterer...")
    # Aggregate monthly spending per category
    monthly_cat = df.groupby(['month', 'category'])['amount'].sum().unstack(fill_value=0)
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(monthly_cat)
    
    kmeans = KMeans(n_clusters=3, random_state=42)
    kmeans.fit(X_scaled)
    
    os.makedirs('models', exist_ok=True)
    joblib.dump(kmeans, 'models/clusterer.pkl')
    joblib.dump(scaler, 'models/cluster_scaler.pkl')
    print("Clustering model saved.")
    
    return kmeans

if __name__ == "__main__":
    from preprocessing import preprocess_data
    df, _, _ = preprocess_data()
    train_clusterer(df)
