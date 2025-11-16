# Quick Start Guide

## Get Started in 3 Steps

### Step 1: Setup
Open PowerShell in the Django directory and run:
```powershell
.\setup.ps1
```

This will:
- Create a virtual environment
- Install all dependencies
- Run database migrations

### Step 2: Create Admin User
```powershell
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### Step 3: Run Server
```powershell
.\run.ps1
```

Or manually:
```powershell
python manage.py runserver
```

## Access Points

- **API Base**: http://127.0.0.1:8000/api/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **API Documentation**: See README.md for all endpoints

## Test the API

### Register a User
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/auth/register/" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"username":"testuser","email":"test@example.com","password":"Test123!","password_confirm":"Test123!"}'
```

### Login
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/auth/login/" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"username":"testuser","password":"Test123!"}' `
  -SessionVariable session
```

### View Menu (No Auth Required)
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/menu/"
```

## Troubleshooting

### Virtual Environment Issues
If you can't activate the venv, you may need to enable script execution:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Port Already in Use
If port 8000 is busy, specify a different port:
```powershell
python manage.py runserver 8080
```

### Database Issues
Reset the database (WARNING: Deletes all data):
```powershell
Remove-Item db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## Next Steps

1. Explore the Admin Panel to add menu items, view orders, etc.
2. Test the API endpoints using the examples in README.md
3. Review features.md to see all implemented features
4. Run tests: `python manage.py test`

Enjoy! 🚀
