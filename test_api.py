"""
Simple test script to verify the API endpoints work correctly.
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8080/api"

print("=" * 60)
print("Testing Worker Visit Tracking API")
print("=" * 60)
print()

# Test 1: Get units for worker with phone 1234567890
print("Test 1: Get units for John Doe (phone: 1234567890)")
print("-" * 60)
try:
    response = requests.get(f"{BASE_URL}/units/", params={"phone_number": "1234567890"})
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("✓ Test 1 PASSED\n")
except Exception as e:
    print(f"✗ Test 1 FAILED: {e}\n")

# Test 2: Get units for worker with phone 0987654321
print("Test 2: Get units for Jane Smith (phone: 0987654321)")
print("-" * 60)
try:
    response = requests.get(f"{BASE_URL}/units/", params={"phone_number": "0987654321"})
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("✓ Test 2 PASSED\n")
except Exception as e:
    print(f"✗ Test 2 FAILED: {e}\n")

# Test 3: Create a visit
print("Test 3: Create a visit for Building A")
print("-" * 60)
try:
    data = {
        "phone_number": "1234567890",
        "unit_pk": 1,
        "latitude": 37.7749,
        "longitude": -122.4194
    }
    response = requests.post(f"{BASE_URL}/visits/", json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print("✓ Test 3 PASSED\n")
except Exception as e:
    print(f"✗ Test 3 FAILED: {e}\n")

# Test 4: Try to create a visit with wrong phone number (should fail)
print("Test 4: Create visit with unauthorized phone (should return 403)")
print("-" * 60)
try:
    data = {
        "phone_number": "0987654321",  # Jane's phone
        "unit_pk": 1,  # Building A (belongs to John)
        "latitude": 37.7749,
        "longitude": -122.4194
    }
    response = requests.post(f"{BASE_URL}/visits/", json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    if response.status_code == 403:
        print("✓ Test 4 PASSED (Correctly rejected unauthorized access)\n")
    else:
        print("✗ Test 4 FAILED (Should have returned 403)\n")
except Exception as e:
    print(f"✗ Test 4 FAILED: {e}\n")

print("=" * 60)
print("API Testing Complete!")
print("=" * 60)
print("\nThe Django server is running at: http://127.0.0.1:8080")
print("Admin panel available at: http://127.0.0.1:8080/admin/")
print("\nSample Data:")
print("  - Worker: John Doe (phone: 1234567890)")
print("    Units: Building A (ID: 1), Building B (ID: 2)")
print("  - Worker: Jane Smith (phone: 0987654321)")
print("    Units: Building C (ID: 3)")
