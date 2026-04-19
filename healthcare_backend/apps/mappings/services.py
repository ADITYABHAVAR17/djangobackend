from rest_framework.exceptions import ValidationError

from apps.mappings.models import PatientDoctorMapping
from apps.patients.models import Patient


def list_mappings_for_user(user):
	return PatientDoctorMapping.objects.select_related("patient", "doctor").filter(
		patient__created_by=user
	)


def assign_doctor_to_patient(patient, doctor, user):
	if patient.created_by != user:
		raise ValidationError({"patient_id": ["You can only assign doctors to your own patients."]})

	if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
		raise ValidationError({"non_field_errors": ["This doctor is already assigned to the patient."]})

	return PatientDoctorMapping.objects.create(patient=patient, doctor=doctor)


def get_patient_doctors(patient_id, user):
	patient = Patient.objects.filter(id=patient_id, created_by=user).first()
	if not patient:
		raise ValidationError({"patient_id": ["Patient not found."]})

	return PatientDoctorMapping.objects.select_related("patient", "doctor").filter(patient=patient)


def delete_mapping(mapping_id, user):
	mapping = PatientDoctorMapping.objects.select_related("patient").filter(id=mapping_id).first()
	if not mapping:
		raise ValidationError({"id": ["Mapping not found."]})

	if mapping.patient.created_by != user:
		raise ValidationError({"id": ["You do not have permission to delete this mapping."]})

	mapping.delete()
