from apps.patients.models import Patient


def get_patients_for_user(user):
	return Patient.objects.filter(created_by=user).order_by("-created_at")


def create_patient_for_user(validated_data, user):
	return Patient.objects.create(created_by=user, **validated_data)
