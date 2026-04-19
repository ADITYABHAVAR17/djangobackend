from django.contrib.auth import authenticate, get_user_model
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.tokens import RefreshToken

from common.utils import normalize_email

User = get_user_model()


def register_user(name, email, password):
	normalized_email = normalize_email(email)
	user = User.objects.create_user(
		username=normalized_email,
		first_name=name,
		email=normalized_email,
		password=password,
	)
	return user


def authenticate_user(email, password):
	normalized_email = normalize_email(email)
	user = User.objects.filter(email=normalized_email).first()
	if not user:
		raise ValidationError({"email": ["User with this email was not found."]})

	authenticated_user = authenticate(username=user.username, password=password)
	if not authenticated_user:
		raise ValidationError({"password": ["Invalid email or password."]})

	refresh = RefreshToken.for_user(authenticated_user)
	return {
		"refresh": str(refresh),
		"access": str(refresh.access_token),
		"user": {
			"id": authenticated_user.id,
			"name": authenticated_user.first_name,
			"email": authenticated_user.email,
		},
	}
