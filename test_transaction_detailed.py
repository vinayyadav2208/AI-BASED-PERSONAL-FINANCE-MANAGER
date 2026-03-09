"""Detailed error checking for transaction endpoint"""
import requests
import json
import traceback

BASE_URL = "http://localhost:8000"

# Login first
print("Logging in...")
login_response = requests.post(
    f"{BASE_URL}/auth/login",
    data={"username": "leo2004", "password": "secure123"}
)

if login_response.status_code != 200:
    print(f"Login failed: {login_response.text}")
    exit(1)

token = login_response.json()['access_token']
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

print(f"✓ Logged in successfully\n")

# Try to add a transaction
print("Adding transaction...")
txn_data = {
    "date": "2026-03-09",
    "description": "rent",
    "amount": 50000.0,
    "payment_method": "Cash",
    "is_income": True
}

try:
    response = requests.post(
        f"{BASE_URL}/transactions/",
        json=txn_data,
        headers=headers
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Headers: {dict(response.headers)}")
    print(f"\nResponse Text:")
    print(response.text)
    
    if response.status_code == 200:
        print("\n✓ SUCCESS!")
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"\n✗ FAILED with status {response.status_code}")
        try:
            error_detail = response.json()
            print("Error JSON:")
            print(json.dumps(error_detail, indent=2))
        except:
            pass
            
except Exception as e:
    print(f"Exception occurred: {e}")
    traceback.print_exc()
