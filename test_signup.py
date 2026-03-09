"""Test the signup endpoint"""
import requests
import json

# Test data
signup_data = {
    "username": "leo2004",
    "password": "secure123",
    "full_name": "wgsm"
}

try:
    print("Testing signup endpoint...")
    print(f"URL: http://localhost:8000/auth/signup")
    print(f"Data: {signup_data}")
    print()
    
    response = requests.post(
        "http://localhost:8000/auth/signup",
        json=signup_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status Code: {response.status_code}")
    print()
    
    if response.status_code == 200:
        print("✓ SIGNUP SUCCESSFUL!")
        data = response.json()
        print(f"Access Token: {data['access_token'][:30]}...")
        print(f"Token Type: {data['token_type']}")
        print()
        print("You can now login in the React app with:")
        print(f"  Username: {signup_data['username']}")
        print(f"  Password: {signup_data['password']}")
    else:
        print("✗ Signup failed!")
        print(f"Response Text: {response.text}")
        try:
            error_json = response.json()
            print(f"Error JSON: {json.dumps(error_json, indent=2)}")
        except:
            pass
        
except requests.exceptions.ConnectionError:
    print("✗ Could not connect to backend server!")
    print("Make sure the server is running on http://localhost:8000")
except Exception as e:
    print(f"✗ Error: {e}")
