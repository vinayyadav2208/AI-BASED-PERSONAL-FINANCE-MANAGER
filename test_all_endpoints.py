"""Test all API endpoints to diagnose the issues"""
import requests
import json

BASE_URL = "http://localhost:8000"

# First, login to get a token
print("=" * 50)
print("TESTING API ENDPOINTS")
print("=" * 50)

# Test 1: Login
print("\n1. Testing Login...")
try:
    login_response = requests.post(
        f"{BASE_URL}/auth/login",
        data={"username": "leo2004", "password": "secure123"}
    )
    print(f"   Status: {login_response.status_code}")
    if login_response.status_code == 200:
        token_data = login_response.json()
        token = token_data['access_token']
        print(f"   ✓ Login successful! Token: {token[:30]}...")
        headers = {"Authorization": f"Bearer {token}"}
    else:
        print(f"   ✗ Login failed: {login_response.text}")
        exit(1)
except Exception as e:
    print(f"   ✗ Error: {e}")
    exit(1)

# Test 2: Add Transaction
print("\n2. Testing Add Transaction...")
try:
    txn_data = {
        "date": "2026-03-09",
        "description": "rent",
        "amount": 50000.0,
        "payment_method": "Cash",
        "is_income": True
    }
    txn_response = requests.post(
        f"{BASE_URL}/transactions/",
        json=txn_data,
        headers=headers
    )
    print(f"   Status: {txn_response.status_code}")
    if txn_response.status_code == 200:
        print(f"   ✓ Transaction added: {txn_response.json()}")
    else:
        print(f"   ✗ Failed: {txn_response.text}")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test 3: Get Transactions
print("\n3. Testing Get Transactions...")
try:
    txns_response = requests.get(f"{BASE_URL}/transactions/", headers=headers)
    print(f"   Status: {txns_response.status_code}")
    if txns_response.status_code == 200:
        txns = txns_response.json()
        print(f"   ✓ Found {len(txns)} transactions")
        for txn in txns[:3]:
            print(f"      - {txn['date']}: {txn['description']} - ₹{txn['amount']} ({txn['category']})")
    else:
        print(f"   ✗ Failed: {txns_response.text}")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test 4: Get Summary
print("\n4. Testing Get Summary...")
try:
    summary_response = requests.get(f"{BASE_URL}/analytics/summary", headers=headers)
    print(f"   Status: {summary_response.status_code}")
    if summary_response.status_code == 200:
        summary = summary_response.json()
        print(f"   ✓ Summary data:")
        print(f"      Total Income: ₹{summary.get('total_income', 0)}")
        print(f"      Total Expenses: ₹{summary.get('total_expenses', 0)}")
        print(f"      Savings: ₹{summary.get('savings', 0)}")
        print(f"      Savings Rate: {summary.get('savings_rate', 0) * 100:.1f}%")
    else:
        print(f"   ✗ Failed: {summary_response.text}")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test 5: Get Monthly Trend
print("\n5. Testing Monthly Trend...")
try:
    trend_response = requests.get(f"{BASE_URL}/analytics/monthly-trend", headers=headers)
    print(f"   Status: {trend_response.status_code}")
    if trend_response.status_code == 200:
        trend = trend_response.json()
        print(f"   ✓ Trend data: {len(trend)} months")
    else:
        print(f"   ✗ Failed: {trend_response.text}")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test 6: Get Category Breakdown
print("\n6. Testing Category Breakdown...")
try:
    cat_response = requests.get(f"{BASE_URL}/analytics/category-breakdown", headers=headers)
    print(f"   Status: {cat_response.status_code}")
    if cat_response.status_code == 200:
        categories = cat_response.json()
        print(f"   ✓ Categories: {categories}")
    else:
        print(f"   ✗ Failed: {cat_response.text}")
except Exception as e:
    print(f"   ✗ Error: {e}")

print("\n" + "=" * 50)
print("TESTING COMPLETE")
print("=" * 50)
