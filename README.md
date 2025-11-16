# Django Back-End - Setup Instructions

This is a Django back-end server for the Orundo Coffee Shop application.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Setup Instructions

### 1. Create and Activate Virtual Environment

#### Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run Migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Admin)

```powershell
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 5. Run the Development Server

```powershell
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

### 6. Access Admin Panel

Navigate to `http://127.0.0.1:8000/admin/` and login with your superuser credentials.

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login user
- `POST /api/auth/logout/` - Logout user (requires authentication)
- `GET /api/auth/profile/` - Get current user profile (requires authentication)

### Menu Items
- `GET /api/menu/` - List all menu items
- `POST /api/menu/` - Create menu item (admin only)
- `GET /api/menu/{id}/` - Get menu item details
- `PUT /api/menu/{id}/` - Update menu item (admin only)
- `DELETE /api/menu/{id}/` - Delete menu item (admin only)

### Orders
- `GET /api/orders/` - List orders (user's own or all for admin)
- `POST /api/orders/` - Create new order
- `GET /api/orders/{id}/` - Get order details
- `PUT /api/orders/{id}/` - Update order (admin only)
- `PATCH /api/orders/{id}/update_status/` - Update order status (admin only)

### Contact Messages
- `GET /api/contact/` - List all messages (admin only)
- `POST /api/contact/` - Send contact message
- `PATCH /api/contact/{id}/mark_read/` - Mark message as read (admin only)

### File Uploads
- `GET /api/files/` - List uploaded files
- `POST /api/files/` - Upload file (requires authentication)
- `GET /api/files/{id}/` - Get file details
- `GET /api/files/{id}/download/` - Download file
- `DELETE /api/files/{id}/` - Delete file (owner or admin)

### Posts
- `GET /api/posts/` - List published posts (or all for admin)
- `POST /api/posts/` - Create post (requires authentication)
- `GET /api/posts/{id}/` - Get post details
- `PUT /api/posts/{id}/` - Update post (author or admin)
- `PATCH /api/posts/{id}/publish/` - Publish post (author or admin)
- `DELETE /api/posts/{id}/` - Delete post (author or admin)

## Testing

Run the test suite:

```powershell
python manage.py test
```

## Features Implemented

See `features.md` for detailed information about implemented features.

## Project Structure

```
Django/
├── backend_django/          # Django project settings
│   ├── __init__.py
│   ├── settings.py         # Project settings
│   ├── urls.py            # Main URL configuration
│   ├── wsgi.py            # WSGI config
│   └── asgi.py            # ASGI config
├── main/                   # Main Django app
│   ├── migrations/        # Database migrations
│   ├── __init__.py
│   ├── admin.py          # Admin panel configuration
│   ├── apps.py           # App configuration
│   ├── models.py         # Database models
│   ├── serializers.py    # DRF serializers
│   ├── views.py          # API views
│   ├── urls.py           # App URL configuration
│   ├── permissions.py    # Custom permissions
│   └── tests.py          # Unit tests
├── media/                # Uploaded files directory
├── staticfiles/          # Static files directory
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Notes

- SQLite database file (`db.sqlite3`) is included for grading purposes
- Make sure to run migrations before starting the server
- Create a superuser to access the admin panel and test admin features
- The server uses session-based authentication
- CORS is configured to allow requests from common frontend development ports
