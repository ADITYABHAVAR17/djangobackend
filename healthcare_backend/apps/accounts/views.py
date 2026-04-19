from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from apps.accounts.serializers import LoginSerializer, RegisterSerializer
from apps.accounts.services import authenticate_user, register_user
from common.response import success_response


class RegisterAPIView(APIView):
	permission_classes = [AllowAny]

	def post(self, request):
		serializer = RegisterSerializer(data=request.data)
		serializer.is_valid(raise_exception=True)

		user = register_user(
			name=serializer.validated_data["name"],
			email=serializer.validated_data["email"],
			password=serializer.validated_data["password"],
		)
		payload = authenticate_user(
			email=serializer.validated_data["email"],
			password=serializer.validated_data["password"],
		)
		payload["user"]["id"] = user.id

		return success_response(payload, "User registered successfully", status.HTTP_201_CREATED)


class LoginAPIView(APIView):
	permission_classes = [AllowAny]

	def post(self, request):
		serializer = LoginSerializer(data=request.data)
		serializer.is_valid(raise_exception=True)

		payload = authenticate_user(
			email=serializer.validated_data["email"],
			password=serializer.validated_data["password"],
		)
		return success_response(payload, "Login successful", status.HTTP_200_OK)
