# AI Finance Manager

An intelligent personal finance management system with automated expense categorization, future spending prediction, anomaly detection, and AI-powered recommendations.

## Features
- **Auto-Categorization**: NLP-based (TF-IDF + Random Forest/XGBoost) classification of transaction descriptions.
- **Expense Prediction**: Multi-model forecasting (Linear Regression, Random Forest, XGBoost, LSTM) with automated best-model selection.
- **Anomaly Detection**: Identifies unusual spending behavior using Isolation Forest.
- **Spending Behavior Clustering**: Groups spending patterns using KMeans.
- **Smart Recommendations**: Rule-based engine for savings potential and budget advice.
- **Streamlit Dashboard**: Interactive visualizations including monthly trends, category breakdown, and prediction charts.
- **FastAPI Backend**: Robust API for transaction management and analytics.

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Initialization & Training**:
   Run this to generate the 20,000+ synthetic records and train all ML models:
   ```bash
   python ml/train_all.py
   ```

3. **Start the Backend API**:
   ```bash
   uvicorn api.main:app --reload
   ```

4. **Launch the Dashboard**:
   In a new terminal:
   ```bash
   streamlit run app.py
   ```

## Folder Structure
- `ml/`: ML models, trainers, and data generator.
- `api/`: FastAPI routers and main app.
- `database/`: SQLAlchemy models and SQLite setup.
- `pages/`: Individual Streamlit dashboard pages.
- `models/`: Saved pkl and h5 models.
- `data/`: CSV datasets.
