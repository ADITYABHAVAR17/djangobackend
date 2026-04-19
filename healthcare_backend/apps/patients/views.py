from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from apps.patients.permissions import IsPatientOwner
from apps.patients.serializers import PatientSerializer
from apps.patients.services import create_patient_for_user, get_patients_for_user


class PatientViewSet(ModelViewSet):
	serializer_class = PatientSerializer
	permission_classes = [IsAuthenticated, IsPatientOwner]

	def get_queryset(self):
		return get_patients_for_user(self.request.user)

	def perform_create(self, serializer):
		serializer.save(created_by=self.request.user)

	def get_object(self):
		obj = super().get_object()
		self.check_object_permissions(self.request, obj)
		return obj
