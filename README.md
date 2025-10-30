# Worker Visit Tracking API

A Django REST API for mobile apps where workers can visit different units and record their visits with GPS coordinates.

## Features

- Worker management with phone-based identification
- Unit management linked to workers
- Visit tracking with GPS coordinates and timestamps
- Full admin panel for managing workers, units, and viewing visits
- RESTful API endpoints for mobile app integration

## Models

### Worker
- `name` (CharField, max_length=255)
- `phone_number` (CharField, max_length=255, unique)

### Unit
- `name` (CharField, max_length=255)
- `worker` (ForeignKey to Worker, required)

### Visit
- `datetime` (DateTimeField, auto_now_add)
- `unit` (ForeignKey to Unit)
- `latitude` (FloatField)
- `longitude` (FloatField)

## API Endpoints

### 1. Get Units List
**GET** `/api/units/`

Get the list of units linked to a specific worker.

**Query Parameters:**
- `phone_number` (required) - Worker's phone number

**Response:**
```json
{
  "units": [
    {
      "id": 1,
      "name": "Unit Name"
    }
  ]
}
```

**Example:**
```bash
curl "http://localhost:8000/api/units/?phone_number=1234567890"
```

### 2. Create Visit
**POST** `/api/visits/`

Create a new visit record.

**Request Body:**
```json
{
  "phone_number": "1234567890",
  "unit_pk": 1,
  "latitude": 40.7128,
  "longitude": -74.0060
}
```

**Response (201 Created):**
```json
{
  "visit_pk": 1,
  "datetime": "2025-10-30T12:34:56.789Z"
}
```

**Error Response (403 Forbidden):**
```json
{
  "error": "This phone number is not linked to the specified unit"
}
```

**Example:**
```bash
curl -X POST http://localhost:8000/api/visits/ \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "1234567890",
    "unit_pk": 1,
    "latitude": 40.7128,
    "longitude": -74.0060
  }'
```

## Admin Panel

Access the admin panel at `/admin/`

### Worker Admin
- Create, edit, delete workers
- Search by name or phone number

### Unit Admin
- Create, edit, delete units
- Search by name or worker name
- Filter by worker

### Visit Admin (View Only)
- View all visits
- Search by worker name or unit name
- Filter by datetime and worker
- Cannot create or delete visits (only through API)

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# Windows (Command Prompt)
venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create a superuser for admin access:
```bash
python manage.py createsuperuser
```

6. (Optional) Create sample data for testing:
```bash
python manage.py create_sample_data
```

7. Run the development server:
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`
The admin panel will be available at `http://localhost:8000/admin/`

## Quick Start with Sample Data

After running `create_sample_data`, you can test the API with these credentials:

**Worker 1: John Doe**
- Phone: `1234567890`
- Units: Building A, Building B

**Worker 2: Jane Smith**
- Phone: `0987654321`
- Units: Building C

## Running Tests

Run the test suite with:
```bash
python manage.py test
```

For verbose output:
```bash
python manage.py test --verbosity=2
```

For specific test cases:
```bash
python manage.py test visits.tests.UnitListAPITest
python manage.py test visits.tests.VisitCreateAPITest
```

## Security Note

This implementation uses phone numbers for authentication as specified in the requirements. For production use, implement proper authentication and authorization mechanisms (JWT, OAuth, etc.).

## Project Structure

```
test-estimation-task/
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── visits/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── manage.py
├── requirements.txt
└── README.md
```
