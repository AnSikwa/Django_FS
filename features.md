# Back-End Features Documentation

This document lists and summarizes the back-end features implemented for the Django-based Orundo Coffee Shop application.

## Summary

This project implements a comprehensive Django REST API back-end with **6 major features** that satisfy the assignment requirements. The implementation follows Django best practices, uses proper authentication and authorization, and provides a robust RESTful API.

---

## ✅ Implemented Features (6 of 4 Required)

### 1. **Serve Files to the Client** ✓

**Implementation:**
- Configured Django to serve static files via `STATIC_URL` and `STATIC_ROOT`
- Configured Django to serve media files via `MEDIA_URL` and `MEDIA_ROOT`
- Implemented file download endpoint in `FileUploadViewSet.download()` method
- Custom `serve_file()` view for serving files from the media directory
- Files are served using Django's `FileResponse` with proper content types

**Files:**
- `backend_django/settings.py` - Static and media file configuration
- `backend_django/urls.py` - URL patterns for serving media files in development
- `main/views.py` - File serving views (`serve_file`, `FileUploadViewSet.download`)

**Endpoints:**
- `GET /api/files/{id}/download/` - Download specific uploaded file
- `GET /api/serve/<filepath>/` - Serve any file from media directory

---

### 2. **Create and Use Django ORM Models** ✓

**Implementation:**
- Created 5 comprehensive Django ORM models with relationships
- All models include appropriate field types, constraints, and validators
- Models use Django's auto-timestamping (`auto_now_add`, `auto_now`)
- Implemented custom model methods and properties
- Foreign key relationships between User and other models
- Custom model permissions defined for fine-grained access control

**Models Created:**
1. **MenuItem** - Menu items with categories, pricing, and availability
2. **Order** - Customer orders with status tracking and JSON item storage
3. **ContactMessage** - Contact form submissions with read status
4. **FileUpload** - File uploads with metadata (size, type, original filename)
5. **Post** - Blog posts/announcements with publish status

**Files:**
- `main/models.py` - All model definitions
- `main/admin.py` - Django admin panel configuration for all models

**Features:**
- Proper `__str__` methods for all models
- Custom `Meta` classes with ordering and permissions
- Automatic timestamp fields
- JSONField for flexible data storage (Order items)
- File upload fields with automatic path management

---

### 3. **Save and Load Files on the Server File System** ✓

**Implementation:**
- File upload functionality via `FileUploadViewSet`
- Files saved to `media/uploads/YYYY/MM/DD/` directory structure
- Automatic extraction and storage of file metadata (size, type, original name)
- File retrieval and download with original filenames preserved
- Support for various file types (images, documents, etc.)

**Files:**
- `main/models.py` - `FileUpload` model with FileField
- `main/views.py` - `FileUploadViewSet` with upload/download logic
- `main/serializers.py` - `FileUploadSerializer` for file handling
- `backend_django/settings.py` - MEDIA_ROOT and MEDIA_URL configuration

**Endpoints:**
- `POST /api/files/` - Upload file (requires authentication)
- `GET /api/files/` - List uploaded files
- `GET /api/files/{id}/` - Get file metadata
- `GET /api/files/{id}/download/` - Download file

**Features:**
- Organized file storage by upload date (YYYY/MM/DD)
- Automatic file size and content type detection
- Original filename preservation
- User association with uploaded files
- Permission-based access control (users see only their files, admins see all)

---

### 4. **Authenticate Requests and Maintain Persistent User Sessions** ✓

**Implementation:**
- Django's built-in authentication system with session management
- User registration with password validation and confirmation
- Login endpoint that creates a persistent session cookie
- Logout endpoint that destroys the session
- Session-based authentication for all protected endpoints
- Password hashing using Django's default PBKDF2 algorithm

**Files:**
- `main/views.py` - Authentication views (register, login, logout, profile)
- `main/serializers.py` - User and registration serializers
- `backend_django/settings.py` - Session and authentication configuration

**Endpoints:**
- `POST /api/auth/register/` - Register new user with password hashing
- `POST /api/auth/login/` - Login and create session
- `POST /api/auth/logout/` - Logout and destroy session
- `GET /api/auth/profile/` - Get current authenticated user's profile

**Features:**
- Passwords hashed before storage (never stored in plain text)
- Session cookies with configurable age (24 hours)
- Password validation (minimum length, complexity requirements)
- Password confirmation on registration
- User profile endpoint for authenticated users
- Session persistence across requests

---

### 5. **Authorize Users Using Model Permissions** ✓

**Implementation:**
- Custom permission classes extending DRF's BasePermission
- Django's built-in permission system with custom model permissions
- Role-based access control (Admin vs Regular Users)
- Object-level permissions for resource ownership
- Permission checks in ViewSets and custom actions

**Custom Permissions Created:**
1. **IsOwnerOrAdmin** - Users can modify their own resources, admins can modify all
2. **IsAdminOrReadOnly** - Anyone can read, only admins can write
3. **CanManageMenu** - Custom permission for menu management
4. **CanManageOrders** - Custom permission for order management

**Model Permissions:**
- `can_manage_menu` - Manage menu items
- `can_manage_orders` - Manage all orders
- `can_update_order_status` - Update order status
- `can_view_messages` - View contact messages
- `can_delete_any_file` - Delete any uploaded file
- `can_publish_post` - Publish posts

**Files:**
- `main/permissions.py` - Custom permission classes
- `main/models.py` - Model-level permission definitions
- `main/views.py` - Permission enforcement in views

**Examples:**
- Regular users can view only their own orders, admins can view all
- Only authenticated users can upload files
- Only file owners or admins can delete files
- Only admins can manage menu items
- Only admins can update order status
- Only post authors or admins can edit/publish posts

---

### 6. **RESTful API with Django REST Framework** ✓ (Extra Feature)

**Implementation:**
- Complete RESTful API following REST principles
- Proper HTTP method usage (GET, POST, PUT, PATCH, DELETE)
- ViewSets for CRUD operations on all resources
- Serializers for data validation and transformation
- Stateless API design with session-based authentication
- Proper HTTP status codes for all responses
- Query parameter filtering and searching
- Custom actions for specific operations

**Files:**
- `main/views.py` - All ViewSets and API views
- `main/serializers.py` - All serializers for data handling
- `main/urls.py` - RESTful URL routing with DefaultRouter
- `backend_django/settings.py` - REST Framework configuration

**ViewSets Created:**
1. **MenuItemViewSet** - Full CRUD for menu items
2. **OrderViewSet** - Order management with status updates
3. **ContactMessageViewSet** - Contact message handling
4. **FileUploadViewSet** - File upload/download/management
5. **PostViewSet** - Blog post management

**RESTful Features:**
- Consistent URL structure (`/api/resource/` and `/api/resource/{id}/`)
- Proper use of HTTP methods for operations
- Query parameters for filtering (e.g., `?category=Coffee`, `?available=true`)
- Nested serializers for related data
- Custom actions (e.g., `update_status`, `mark_read`, `publish`, `download`)
- CORS configuration for cross-origin requests
- Pagination support (via DRF defaults)
- Error handling with appropriate status codes

**Endpoints:** 35+ RESTful endpoints across all resources

---

## Best Practices Implemented

### 1. **Python Virtual Environment**
- `requirements.txt` file for dependency management
- All packages frozen with specific versions
- Easy setup with `pip install -r requirements.txt`

### 2. **Proper HTTP Routes and Methods**
- GET for retrieving data
- POST for creating resources
- PUT/PATCH for updating resources
- DELETE for removing resources
- Proper status codes (200, 201, 400, 401, 403, 404, etc.)

### 3. **Data Encryption**
- Passwords hashed using Django's PBKDF2 algorithm
- Never store sensitive data in plain text
- Django's built-in security middleware enabled

### 4. **RESTful API Design**
- Stateless operations
- Independent requests
- Proper resource naming
- Consistent response format
- HTTP/HTTPS standards followed

### 5. **Git Best Practices**
- `.gitignore` file excludes `venv/`, `__pycache__/`, and other unnecessary files
- SQLite database included for grading (as per assignment instructions)
- Clean commit history (recommended: use feature branches and pull requests)

### 6. **Code Organization**
- Clear separation of concerns (models, views, serializers, permissions)
- Modular code structure
- Comprehensive docstrings
- Proper Django app structure

### 7. **Testing**
- Unit tests for models, views, and authentication
- Test cases in `main/tests.py`
- Run with `python manage.py test`

---

## Technology Stack

- **Django 4.2.7** - Web framework
- **Django REST Framework 3.14.0** - RESTful API toolkit
- **django-cors-headers 4.3.1** - CORS support
- **Pillow 10.1.0** - Image processing
- **python-dotenv 1.0.0** - Environment variable management
- **SQLite3** - Database (included with Python)

---

## Database Schema

The application uses 5 main models with the following relationships:

```
User (Django built-in)
├── Order (ForeignKey: user)
├── FileUpload (ForeignKey: user)
└── Post (ForeignKey: author)

MenuItem (independent)
ContactMessage (independent)
```

---

## Security Features

1. **Authentication**
   - Session-based authentication
   - Password hashing (PBKDF2)
   - CSRF protection
   - Secure session cookies

2. **Authorization**
   - Model-level permissions
   - Object-level permissions
   - Role-based access control
   - Custom permission classes

3. **Data Validation**
   - Serializer validation
   - Model field validation
   - Input sanitization

4. **Security Middleware**
   - Django security middleware enabled
   - XFrame protection
   - Content type sniffing protection

---

## Testing the Features

### 1. Test File Serving
```bash
# Upload a file
curl -X POST http://localhost:8000/api/files/ \
  -H "Cookie: sessionid=<your-session>" \
  -F "file=@test.pdf" \
  -F "description=Test file"

# Download the file
curl http://localhost:8000/api/files/1/download/ -o downloaded.pdf
```

### 2. Test Django ORM Models
```bash
# Create a menu item (admin required)
curl -X POST http://localhost:8000/api/menu/ \
  -H "Content-Type: application/json" \
  -H "Cookie: sessionid=<admin-session>" \
  -d '{"name":"Espresso","description":"Strong coffee","price":"3.99","category":"Coffee"}'
```

### 3. Test Authentication
```bash
# Register
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"john","email":"john@example.com","password":"Pass123!","password_confirm":"Pass123!"}'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -c cookies.txt \
  -d '{"username":"john","password":"Pass123!"}'
```

### 4. Test Authorization
```bash
# Try to access admin-only endpoint as regular user (should fail)
curl -X POST http://localhost:8000/api/menu/ \
  -H "Cookie: sessionid=<regular-user-session>" \
  -d '{"name":"Test",...}'
# Returns 403 Forbidden
```

---

## Conclusion

This Django back-end implementation exceeds the assignment requirements by implementing **6 features** (requirement was 4):

1. ✅ Serve files to the client
2. ✅ Create and use Django ORM models
3. ✅ Save and load files on the server file system
4. ✅ Authenticate requests and maintain persistent user sessions
5. ✅ Authorize users using model permissions
6. ✅ RESTful API with Django REST Framework (extra feature)

All features follow Django best practices, implement proper security measures, and provide a robust foundation for the coffee shop application.
