# Quick Start Script
# Run this after setup.ps1 to start the development server

Write-Host "=== Starting Django Development Server ===" -ForegroundColor Green
Write-Host ""

# Activate virtual environment if not already activated
if (-not $env:VIRTUAL_ENV) {
    Write-Host "Activating virtual environment..." -ForegroundColor Yellow
    & .\venv\Scripts\Activate.ps1
}

# Run migrations (in case there are new ones)
Write-Host "Checking for migrations..." -ForegroundColor Yellow
python manage.py migrate

Write-Host ""
Write-Host "Starting server at http://127.0.0.1:8000/" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Start the development server
python manage.py runserver
