from rest_framework import viewsets, status, permissions
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404
from .models import MenuItem, Order, ContactMessage, FileUpload, Post
from .serializers import (
    UserSerializer, RegisterSerializer, MenuItemSerializer,
    OrderSerializer, ContactMessageSerializer, FileUploadSerializer,
    PostSerializer
)
from .permissions import IsOwnerOrAdmin, IsAdminOrReadOnly, CanManageMenu, CanManageOrders
import os


# Authentication Views
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_view(request):
    """Register a new user"""
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response({
            'message': 'User created successfully',
            'user': UserSerializer(user).data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_view(request):
    """Login user and create session"""
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({
            'error': 'Please provide both username and password'
        }, status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(request, username=username, password=password)

    if user is not None:
        login(request, user)
        return Response({
            'message': 'Login successful',
            'user': UserSerializer(user).data
        }, status=status.HTTP_200_OK)
    else:
        return Response({
            'error': 'Invalid credentials'
        }, status=status.HTTP_401_UNAUTHORIZED)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def logout_view(request):
    """Logout user and destroy session"""
    logout(request)
    return Response({
        'message': 'Logout successful'
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def profile_view(request):
    """Get current user profile"""
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


# MenuItem ViewSet
class MenuItemViewSet(viewsets.ModelViewSet):
    """
    ViewSet for MenuItem model.
    GET: Anyone can view menu items
    POST/PUT/DELETE: Only admins or users with can_manage_menu permission
    """
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [CanManageMenu]

    def get_queryset(self):
        queryset = MenuItem.objects.all()
        # Filter by availability if requested
        is_available = self.request.query_params.get('available', None)
        if is_available is not None:
            queryset = queryset.filter(is_available=is_available.lower() == 'true')
        # Filter by category if requested
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category__iexact=category)
        return queryset


# Order ViewSet
class OrderViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Order model.
    POST: Anyone can create orders
    GET: Users can view their own orders, admins can view all
    PUT/DELETE: Only admins
    """
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [CanManageOrders]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff or user.has_perm('main.can_manage_orders'):
            # Admins see all orders
            return Order.objects.all()
        elif user.is_authenticated:
            # Regular users see only their orders
            return Order.objects.filter(user=user)
        else:
            # Anonymous users see no orders
            return Order.objects.none()

    def perform_create(self, serializer):
        # Associate order with user if authenticated
        if self.request.user.is_authenticated:
            serializer.save(user=self.request.user)
        else:
            serializer.save()

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAdminUser])
    def update_status(self, request, pk=None):
        """Update order status (admin only)"""
        order = self.get_object()
        new_status = request.data.get('status')
        
        if new_status not in dict(Order.STATUS_CHOICES):
            return Response({
                'error': 'Invalid status'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        order.status = new_status
        order.save()
        
        return Response({
            'message': 'Order status updated',
            'order': OrderSerializer(order).data
        })


# ContactMessage ViewSet
class ContactMessageViewSet(viewsets.ModelViewSet):
    """
    ViewSet for ContactMessage model.
    POST: Anyone can send messages
    GET/PUT/DELETE: Only admins
    """
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer

    def get_permissions(self):
        if self.action == 'create':
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAdminUser])
    def mark_read(self, request, pk=None):
        """Mark message as read (admin only)"""
        message = self.get_object()
        message.is_read = True
        message.save()
        return Response({
            'message': 'Message marked as read'
        })


# FileUpload ViewSet
class FileUploadViewSet(viewsets.ModelViewSet):
    """
    ViewSet for FileUpload model.
    Authenticated users can upload and view their files.
    Admins can view and delete all files.
    """
    queryset = FileUpload.objects.all()
    serializer_class = FileUploadSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdmin]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff or user.has_perm('main.can_delete_any_file'):
            return FileUpload.objects.all()
        return FileUpload.objects.filter(user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        """Download a file"""
        file_upload = self.get_object()
        try:
            return FileResponse(
                file_upload.file.open('rb'),
                as_attachment=True,
                filename=file_upload.original_filename
            )
        except FileNotFoundError:
            raise Http404("File not found")


# Post ViewSet
class PostViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Post model.
    GET: Anyone can view published posts
    POST/PUT/DELETE: Only authenticated users (own posts) or admins (all posts)
    """
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrAdmin]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Post.objects.all()
        elif self.request.user.is_authenticated:
            # Authenticated users see published posts and their own unpublished posts
            return Post.objects.filter(is_published=True) | Post.objects.filter(author=self.request.user)
        else:
            # Anonymous users only see published posts
            return Post.objects.filter(is_published=True)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAuthenticated])
    def publish(self, request, pk=None):
        """Publish a post"""
        post = self.get_object()
        
        # Check if user has permission to publish
        if not (request.user.is_staff or request.user.has_perm('main.can_publish_post') or post.author == request.user):
            return Response({
                'error': 'You do not have permission to publish this post'
            }, status=status.HTTP_403_FORBIDDEN)
        
        post.is_published = True
        post.save()
        
        return Response({
            'message': 'Post published successfully',
            'post': PostSerializer(post).data
        })


# Serve static files view
@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def serve_file(request, filepath):
    """Serve files from media directory"""
    from django.conf import settings
    file_path = os.path.join(settings.MEDIA_ROOT, filepath)
    
    if os.path.exists(file_path):
        return FileResponse(open(file_path, 'rb'))
    else:
        raise Http404("File not found")
