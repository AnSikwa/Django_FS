from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create a router and register viewsets
router = DefaultRouter()
router.register(r'menu', views.MenuItemViewSet, basename='menu')
router.register(r'orders', views.OrderViewSet, basename='order')
router.register(r'contact', views.ContactMessageViewSet, basename='contact')
router.register(r'files', views.FileUploadViewSet, basename='file')
router.register(r'posts', views.PostViewSet, basename='post')

urlpatterns = [
    # Authentication endpoints
    path('auth/register/', views.register_view, name='register'),
    path('auth/login/', views.login_view, name='login'),
    path('auth/logout/', views.logout_view, name='logout'),
    path('auth/profile/', views.profile_view, name='profile'),
    
    # File serving
    path('serve/<path:filepath>/', views.serve_file, name='serve_file'),
    
    # Include router URLs
    path('', include(router.urls)),
]
