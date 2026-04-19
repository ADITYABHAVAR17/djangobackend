from rest_framework import serializers

from apps.doctors.models import Doctor
from apps.doctors.serializers import DoctorSerializer
from apps.mappings.models import PatientDoctorMapping
from apps.patients.models import Patient
from apps.patients.serializers import PatientSerializer


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
	patient_id = serializers.PrimaryKeyRelatedField(
		source="patient",
		queryset=Patient.objects.all(),
		write_only=True,
	)
	doctor_id = serializers.PrimaryKeyRelatedField(
		source="doctor",
		queryset=Doctor.objects.all(),
		write_only=True,
	)
	patient = PatientSerializer(read_only=True)
	doctor = DoctorSerializer(read_only=True)

	class Meta:
		model = PatientDoctorMapping
		fields = [
			"id",
			"patient_id",
			"doctor_id",
			"patient",
			"doctor",
			"created_at",
			"updated_at",
		]
		read_only_fields = ["id", "patient", "doctor", "created_at", "updated_at"]
