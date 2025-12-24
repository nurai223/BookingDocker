from rest_framework.permissions import BasePermission


class BookingAndReview(BasePermission):
    def has_permission(self, request, view):
        if request.user.user_role == 'client':
            return True
        elif request.user.user_role == 'owner':
            return False




