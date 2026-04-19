from django.contrib.auth import get_user_model
from rest_framework import serializers

from common.utils import normalize_email

User = get_user_model()


class RegisterSerializer(serializers.Serializer):
	name = serializers.CharField(max_length=150)
	email = serializers.EmailField()
	password = serializers.CharField(write_only=True, min_length=8)

	def validate_email(self, value):
		email = normalize_email(value)
		if User.objects.filter(email=email).exists():
			raise serializers.ValidationError("A user with this email already exists.")
		return email


class LoginSerializer(serializers.Serializer):
	email = serializers.EmailField()
	password = serializers.CharField(write_only=True)
