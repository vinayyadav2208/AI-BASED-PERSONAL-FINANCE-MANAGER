from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.metrics import accuracy_score, f1_score
import pandas as pd
import joblib
import os

def train_categorizer(df):
    print("Training NLP Categorizer...")
    X = df['description']
    y = df['category_encoded']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    tfidf = TfidfVectorizer(max_features=1000, stop_words='english')
    X_train_tfidf = tfidf.fit_transform(X_train)
    X_test_tfidf = tfidf.transform(X_test)
    
    # Model Comparison
    models = {
        'RandomForest': RandomForestClassifier(n_estimators=100, random_state=42),
        'XGBoost': XGBClassifier(random_state=42)
    }
    
    best_model = None
    best_f1 = 0
    results = {}
    
    for name, model in models.items():
        model.fit(X_train_tfidf, y_train)
        y_pred = model.predict(X_test_tfidf)
        acc = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, average='weighted')
        results[name] = {'accuracy': acc, 'f1': f1}
        print(f"{name} - Accuracy: {acc:.4f}, F1: {f1:.4f}")
        
        if f1 > best_f1:
            best_f1 = f1
            best_model = model
            
    # Save the best model and tfidf
    os.makedirs('models', exist_ok=True)
    joblib.dump(best_model, 'models/categorizer_model.pkl')
    joblib.dump(tfidf, 'models/tfidf_vectorizer.pkl')
    
    return results

if __name__ == "__main__":
    from preprocessing import preprocess_data
    df, _, _ = preprocess_data()
    train_categorizer(df)
