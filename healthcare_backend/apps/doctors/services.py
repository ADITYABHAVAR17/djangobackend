from apps.doctors.models import Doctor


def get_all_doctors():
	return Doctor.objects.all().order_by("-created_at")
