# API Testing Examples

This document provides examples for testing the API using cURL, PowerShell, and Python.

## Prerequisites

- Server running on `http://localhost:8000`
- Sample data created using `python manage.py create_sample_data`

## 1. Get Units List

### Using cURL (Windows PowerShell)
```powershell
curl.exe "http://localhost:8000/api/units/?phone_number=1234567890"
```

### Using PowerShell Invoke-RestMethod
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/units/?phone_number=1234567890" -Method GET
```

### Using Python
```python
import requests

response = requests.get(
    'http://localhost:8000/api/units/',
    params={'phone_number': '1234567890'}
)
print(response.json())
```

### Expected Response
```json
{
  "units": [
    {
      "id": 1,
      "name": "Building A"
    },
    {
      "id": 2,
      "name": "Building B"
    }
  ]
}
```

## 2. Create a Visit

### Using cURL (Windows PowerShell)
```powershell
curl.exe -X POST "http://localhost:8000/api/visits/" `
  -H "Content-Type: application/json" `
  -d '{\"phone_number\": \"1234567890\", \"unit_pk\": 1, \"latitude\": 40.7128, \"longitude\": -74.0060}'
```

### Using PowerShell Invoke-RestMethod
```powershell
$body = @{
    phone_number = "1234567890"
    unit_pk = 1
    latitude = 40.7128
    longitude = -74.0060
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/visits/" `
  -Method POST `
  -Body $body `
  -ContentType "application/json"
```

### Using Python
```python
import requests

response = requests.post(
    'http://localhost:8000/api/visits/',
    json={
        'phone_number': '1234567890',
        'unit_pk': 1,
        'latitude': 40.7128,
        'longitude': -74.0060
    }
)
print(response.json())
```

### Expected Response (Success)
```json
{
  "visit_pk": 1,
  "datetime": "2025-10-30T12:34:56.789012Z"
}
```

## 3. Error Scenarios

### Invalid Phone Number
```powershell
curl.exe "http://localhost:8000/api/units/?phone_number=9999999999"
```

**Response (404):**
```json
{
  "error": "Worker with this phone number does not exist"
}
```

### Phone Not Linked to Unit
```powershell
curl.exe -X POST "http://localhost:8000/api/visits/" `
  -H "Content-Type: application/json" `
  -d '{\"phone_number\": \"0987654321\", \"unit_pk\": 1, \"latitude\": 40.7128, \"longitude\": -74.0060}'
```

**Response (403):**
```json
{
  "error": "This phone number is not linked to the specified unit"
}
```

### Missing Required Fields
```powershell
curl.exe -X POST "http://localhost:8000/api/visits/" `
  -H "Content-Type: application/json" `
  -d '{\"phone_number\": \"1234567890\", \"unit_pk\": 1}'
```

**Response (400):**
```json
{
  "latitude": ["This field is required."],
  "longitude": ["This field is required."]
}
```

## 4. Testing with Postman

### Get Units
- **Method:** GET
- **URL:** `http://localhost:8000/api/units/`
- **Query Parameters:**
  - `phone_number`: `1234567890`

### Create Visit
- **Method:** POST
- **URL:** `http://localhost:8000/api/visits/`
- **Headers:**
  - `Content-Type`: `application/json`
- **Body (raw JSON):**
```json
{
    "phone_number": "1234567890",
    "unit_pk": 1,
    "latitude": 40.7128,
    "longitude": -74.0060
}
```

## 5. Sample Data Reference

After running `python manage.py create_sample_data`:

| Worker | Phone Number | Units |
|--------|-------------|-------|
| John Doe | 1234567890 | Building A (ID: 1), Building B (ID: 2) |
| Jane Smith | 0987654321 | Building C (ID: 3) |

### Valid Test Combinations:
- ✅ Phone `1234567890` + Unit `1` (Building A)
- ✅ Phone `1234567890` + Unit `2` (Building B)
- ✅ Phone `0987654321` + Unit `3` (Building C)
- ❌ Phone `0987654321` + Unit `1` (Not authorized)
- ❌ Phone `1234567890` + Unit `3` (Not authorized)
