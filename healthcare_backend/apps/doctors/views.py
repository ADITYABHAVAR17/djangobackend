from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from apps.doctors.models import Doctor
from apps.doctors.serializers import DoctorSerializer
from apps.doctors.services import get_all_doctors


class DoctorViewSet(ModelViewSet):
	serializer_class = DoctorSerializer
	permission_classes = [IsAuthenticated]

	def get_queryset(self):
		return get_all_doctors()
