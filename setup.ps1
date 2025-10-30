# Worker Visit Tracking API - Quick Setup Script for Windows
# Run this script in PowerShell: .\setup.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Worker Visit Tracking API - Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Create virtual environment
Write-Host "[1/7] Creating virtual environment..." -ForegroundColor Yellow
python -m venv venv
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to create virtual environment" -ForegroundColor Red
    exit 1
}
Write-Host "✓ Virtual environment created" -ForegroundColor Green
Write-Host ""

# Step 2: Activate virtual environment
Write-Host "[2/7] Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
Write-Host "✓ Virtual environment activated" -ForegroundColor Green
Write-Host ""

# Step 3: Install dependencies
Write-Host "[3/7] Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to install dependencies" -ForegroundColor Red
    exit 1
}
Write-Host "✓ Dependencies installed" -ForegroundColor Green
Write-Host ""

# Step 4: Make migrations
Write-Host "[4/7] Creating database migrations..." -ForegroundColor Yellow
python manage.py makemigrations
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to create migrations" -ForegroundColor Red
    exit 1
}
Write-Host "✓ Migrations created" -ForegroundColor Green
Write-Host ""

# Step 5: Apply migrations
Write-Host "[5/7] Applying migrations..." -ForegroundColor Yellow
python manage.py migrate
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to apply migrations" -ForegroundColor Red
    exit 1
}
Write-Host "✓ Migrations applied" -ForegroundColor Green
Write-Host ""

# Step 6: Create sample data
Write-Host "[6/7] Creating sample data..." -ForegroundColor Yellow
python manage.py create_sample_data
if ($LASTEXITCODE -ne 0) {
    Write-Host "Warning: Failed to create sample data (you can do this later)" -ForegroundColor Yellow
} else {
    Write-Host "✓ Sample data created" -ForegroundColor Green
}
Write-Host ""

# Step 7: Create superuser prompt
Write-Host "[7/7] Create admin superuser..." -ForegroundColor Yellow
Write-Host "You will now be prompted to create a superuser for the admin panel." -ForegroundColor Cyan
python manage.py createsuperuser

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To start the development server, run:" -ForegroundColor Yellow
Write-Host "  python manage.py runserver" -ForegroundColor White
Write-Host ""
Write-Host "API will be available at:" -ForegroundColor Yellow
Write-Host "  http://localhost:8000/api/" -ForegroundColor White
Write-Host ""
Write-Host "Admin panel will be available at:" -ForegroundColor Yellow
Write-Host "  http://localhost:8000/admin/" -ForegroundColor White
Write-Host ""
Write-Host "For API testing examples, see API_TESTING.md" -ForegroundColor Yellow
Write-Host ""
