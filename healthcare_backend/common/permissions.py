from rest_framework.permissions import BasePermission


class IsOwner(BasePermission):
	owner_field = "created_by"

	def has_object_permission(self, request, view, obj):
		return getattr(obj, self.owner_field, None) == request.user
