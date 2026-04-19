from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from apps.doctors.models import Doctor
from apps.mappings.serializers import PatientDoctorMappingSerializer
from apps.mappings.services import (
	assign_doctor_to_patient,
	delete_mapping,
	get_patient_doctors,
	list_mappings_for_user,
)
from apps.patients.models import Patient
from common.response import success_response


class PatientDoctorMappingListCreateAPIView(APIView):
	permission_classes = [IsAuthenticated]

	def get(self, request):
		mappings = list_mappings_for_user(request.user)
		serializer = PatientDoctorMappingSerializer(mappings, many=True)
		return success_response(serializer.data, "Mappings fetched successfully")

	def post(self, request):
		serializer = PatientDoctorMappingSerializer(data=request.data)
		serializer.is_valid(raise_exception=True)

		patient = get_object_or_404(Patient, id=serializer.validated_data["patient"].id)
		doctor = get_object_or_404(Doctor, id=serializer.validated_data["doctor"].id)
		mapping = assign_doctor_to_patient(patient, doctor, request.user)

		output = PatientDoctorMappingSerializer(mapping)
		return success_response(output.data, "Doctor assigned successfully", status.HTTP_201_CREATED)


class PatientDoctorMappingDetailActionAPIView(APIView):
	permission_classes = [IsAuthenticated]

	def get(self, request, lookup_id):
		mappings = get_patient_doctors(lookup_id, request.user)
		serializer = PatientDoctorMappingSerializer(mappings, many=True)
		return success_response(serializer.data, "Patient doctors fetched successfully")

	def delete(self, request, lookup_id):
		delete_mapping(lookup_id, request.user)
		return success_response(None, "Mapping removed successfully", status.HTTP_204_NO_CONTENT)
