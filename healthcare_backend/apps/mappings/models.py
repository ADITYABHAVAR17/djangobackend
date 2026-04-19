from django.db import models

from apps.doctors.models import Doctor
from apps.patients.models import Patient
from core.models import BaseModel


class PatientDoctorMapping(BaseModel):
	patient = models.ForeignKey(
		Patient,
		on_delete=models.CASCADE,
		related_name="doctor_mappings",
	)
	doctor = models.ForeignKey(
		Doctor,
		on_delete=models.CASCADE,
		related_name="patient_mappings",
	)

	class Meta:
		constraints = [
			models.UniqueConstraint(
				fields=["patient", "doctor"],
				name="unique_patient_doctor_mapping",
			)
		]
		indexes = [
			models.Index(fields=["patient"]),
			models.Index(fields=["doctor"]),
		]

	def __str__(self):
		return f"Patient {self.patient_id} -> Doctor {self.doctor_id}"
