# AI-Based Personal Finance Manager - Project Report

## Executive Summary
The AI-Based Personal Finance Manager is a comprehensive platform designed to provide users with deep insights into their financial health. By leveraging cutting-edge Machine Learning and Natural Language Processing, the system automates mundane tasks like expense categorization and provides proactive recommendations to improve savings.

## System Architecture

### 1. Data Layer
- **Synthetic Generator**: Creates 20,000+ realistic financial transactions including salaries, bills, and discretionary spending.
- **Database**: SQLite-driven backend using SQLAlchemy ORM for transaction persistence.

### 2. Machine Learning Layer
- **NLP Categorization**: Uses TF-IDF vectorization and an ensemble of **Random Forest** and **XGBoost** to classify descriptions into 7 categories (Food, Transport, Bills, etc.).
- **Expense Prediction**: A multi-model pipeline comparing **Linear Regression**, **Random Forest**, **XGBoost**, and **LSTM (Long Short-Term Memory)** networks. The system automatically selects the model with the lowest RMSE using cross-validation.
- **Anomaly Detection**: Employs **Isolation Forest** to flag unusual spending spikes relative to historical behavior.
- **Behavioral Clustering**: Uses **KMeans** to identify user "spending personas."

### 3. Application Layer
- **FastAPI Backend**: A high-performance REST API handling data retrieval, transaction creation (with on-the-fly AI categorization), and analytics.
- **Streamlit Frontend**: A premium, responsive dashboard featuring:
  - Real-time KPI metrics.
  - Interactive Plotly visualizations.
  - Forecast visualizations.
  - Rule-based AI advisory system.

## Performance Results (Targeted)
- **Categorization Accuracy**: ~95% on synthetic data.
- **Prediction Error (RMSE)**: Optimized using auto-selection to ensure minimal variance in forecasts.
- **Scalability**: Capable of handling thousands of records with sub-second API response times.

## Future Improvements
- Integration with live Bank APIs (Plaid/Salt Edge).
- Real-time push notifications for anomalies.
- Advanced multi-objective budget optimization.
