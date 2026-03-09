"""Check what data format the analytics endpoints return"""
import requests

BASE_URL = "http://localhost:8000"

# Login
login_response = requests.post(
    f"{BASE_URL}/auth/login",
    data={"username": "leo2004", "password": "secure123"}
)
token = login_response.json()['access_token']
headers = {"Authorization": f"Bearer {token}"}

print("=" * 60)
print("ANALYTICS DATA FORMAT CHECK")
print("=" * 60)

# Get Monthly Trend
print("\n1. Monthly Trend Data:")
trend = requests.get(f"{BASE_URL}/analytics/monthly-trend", headers=headers).json()
print(f"   Type: {type(trend)}")
print(f"   Length: {len(trend)}")
if trend:
    print(f"   Sample: {trend[0]}")
    print(f"   Keys: {trend[0].keys() if trend else 'N/A'}")
print(f"   Full data: {trend}")

# Get Category Breakdown
print("\n2. Category Breakdown Data:")
categories = requests.get(f"{BASE_URL}/analytics/category-breakdown", headers=headers).json()
print(f"   Type: {type(categories)}")
print(f"   Data: {categories}")

# Get Summary
print("\n3. Summary Data:")
summary = requests.get(f"{BASE_URL}/analytics/summary", headers=headers).json()
print(f"   Data: {summary}")

print("\n" + "=" * 60)
