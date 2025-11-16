from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object or admin to edit it.
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions are only allowed to the owner or admin
        return obj.user == request.user or request.user.is_staff


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow admins to edit.
    """
    def has_permission(self, request, view):
        # Read permissions are allowed to any request
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions are only allowed to admin users
        return request.user and request.user.is_staff


class CanManageMenu(permissions.BasePermission):
    """
    Custom permission for menu management.
    """
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and (request.user.is_staff or request.user.has_perm('main.can_manage_menu'))


class CanManageOrders(permissions.BasePermission):
    """
    Custom permission for order management.
    """
    def has_permission(self, request, view):
        if request.method == 'GET':
            return request.user and request.user.is_authenticated
        if request.method == 'POST':
            return True  # Anyone can create an order
        return request.user and (request.user.is_staff or request.user.has_perm('main.can_manage_orders'))

    def has_object_permission(self, request, view, obj):
        if request.method == 'GET':
            # Users can view their own orders, admins can view all
            return obj.user == request.user or request.user.is_staff
        # Only admins can update/delete orders
        return request.user.is_staff or request.user.has_perm('main.can_update_order_status')
