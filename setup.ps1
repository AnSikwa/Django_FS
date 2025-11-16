# Django Setup and Run Script
# This script sets up the Django environment and runs the development server

Write-Host "=== Django Back-End Setup ===" -ForegroundColor Green
Write-Host ""

# Check if venv exists
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "Virtual environment created!" -ForegroundColor Green
    Write-Host ""
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Install requirements
Write-Host "Installing requirements..." -ForegroundColor Yellow
pip install -r requirements.txt

Write-Host ""
Write-Host "=== Running Migrations ===" -ForegroundColor Green
python manage.py makemigrations
python manage.py migrate

Write-Host ""
Write-Host "=== Setup Complete! ===" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Create a superuser: python manage.py createsuperuser" -ForegroundColor White
Write-Host "2. Run the server: python manage.py runserver" -ForegroundColor White
Write-Host "3. Access admin panel: http://127.0.0.1:8000/admin/" -ForegroundColor White
Write-Host "4. API documentation: See README.md" -ForegroundColor White
Write-Host ""
