# AI Finance Manager - Quick Start Guide 🚀

## Application is NOW RUNNING! ✅

### Access the Applications:

1. **React Web App (Main Interface)**: http://localhost:5173/
   - Modern, interactive dashboard  
   - Add and track transactions
   - View predictions and analytics
   - Real-time AI categorization

2. **Streamlit Dashboard**: http://localhost:8501/
   - Statistical visualizations
   - Financial overview
   - ML-based insights

3. **FastAPI Backend**: http://localhost:8000/
   - RESTful API
   - API documentation: http://localhost:8000/docs

---

## How to Use the Application

### Step 1: Create an Account or Login

1. Open http://localhost:5173/ in your browser
2. Click "Sign up" if you don't have an account
3. Fill in:
   - Username: (choose any username)
   - Password: (choose a secure password)
   - Full Name: (your name)
4. Click "Sign up" - you'll be logged in automatically

**OR use the signup API directly:**
```powershell
$body = @{
    username = "testuser"
    password = "testpass123"
    full_name = "Test User"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/auth/signup" -Method POST -Body $body -ContentType "application/json"
```

### Step 2: Add Transactions

Once logged in, you can:

1. **Add a Transaction**:
   - Navigate to "Transaction Tracker" page
   - Fill in the form:
     - Date: Select the transaction date
     - Description: e.g., "Starbucks Coffee", "Grocery Shopping"
     - Amount: Enter the amount (e.g., 50.00)
     - Payment Method: Choose from Cash, Debit Card, Credit Card, UPI, etc.
     - Is this Income?: Check if it's income, uncheck for expenses
   - Click "Add Transaction"
   - **AI will automatically categorize** your transaction!

2. **View Transactions**:
   - See all your transactions in the table below
   - View auto-assigned categories
   - Delete transactions if needed

### Step 3: Explore Analytics

1. **Dashboard**: 
   - View monthly spending trends
   - See category-wise distribution
   - Track your financial overview

2. **Predictions**:
   - Get AI-powered spending predictions
   - See forecast for next month

3. **Recommendations**:
   - Receive personalized savings tips
   - Budget optimization suggestions

4. **Anomaly Detection**:
   - Identify unusual spending patterns
   - Get alerts for irregular transactions

---

## Features

### ✨ AI-Powered Capabilities

1. **Auto-Categorization**: ML model categorizes transactions automatically
   - Food & Dining
   - Shopping
   - Transport
   - Entertainment
   - Bills & Utilities
   - Healthcare
   - And more...

2. **Spending Predictions**: Forecast future expenses based on historical data

3. **Anomaly Detection**: Identify unusual spending patterns

4. **Smart Recommendations**: Get personalized financial advice

### 🔒 Security

- JWT-based authentication
- Secure password hashing with bcrypt
- User-specific data isolation

### 📊 Visualizations

- Monthly spending trends
- Category distribution charts
- Income vs. expense analytics
- Interactive dashboards

---

## Troubleshooting

### "Failed to add transaction" Error

**Solution updated!** The app now shows detailed error messages. If you see:

1. **"Please login to view transactions"** → You need to login first
2. **"Could not validate credentials"** → Your session expired, login again  
3. **Network error** → Check if backend is running on port 8000

### Backend Not Running

If the backend is down, restart it:
```powershell
cd C:\Users\K_Indra\OneDrive\Desktop\AI_Finance_Manager
& .venv\Scripts\Activate.ps1
uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
```

### React App Not Running

Restart the React dev server:
```powershell
cd C:\Users\K_Indra\OneDrive\Desktop\AI_Finance_Manager\react-app
npm run dev
```

### Port Already in Use

If you get "address already in use":
```powershell
# Kill process on port 8000
Get-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess | Stop-Process -Force

# Or use a different port
uvicorn api.main:app --host 0.0.0.0 --port 8001 --reload
```

---

## API Endpoints

### Authentication
- `POST /auth/signup` - Create new account
- `POST /auth/login` - Login and get token

### Transactions
- `GET /transactions/` - Get all user transactions
- `POST /transactions/` - Add new transaction (auto-categorized)
- `DELETE /transactions/{id}` - Delete a transaction

### Analytics
- `GET /analytics/summary` - Financial summary
- `GET /analytics/monthly-trend` - Monthly spending trend  
- `GET /analytics/category-breakdown` - Category distribution

### Predictions
- `GET /predictions/next-month` - Spending forecast
- `GET /predictions/anomalies` - Detect unusual transactions

### Recommendations
- `GET /recommendations/` - Get personalized advice

---

## Technologies Used

### Frontend
- React 18
- React Router
- Axios
- Lucide Icons
- Vite

### Backend
- FastAPI
- SQLAlchemy
- JWT (python-jose)
- Passlib (bcrypt)

### Machine Learning
- scikit-learn
- pandas
- numpy
- joblib

### Database
- SQLite

---

## Current Status

✅ Backend API running on http://localhost:8000  
✅ React App running on http://localhost:5173  
✅ Streamlit running on http://localhost:8501  
✅ ML Models trained and ready  
✅ Database initialized  
✅ Enhanced error handling added  

**Ready to use!** Just signup and start tracking your finances! 🎉
