from django.db import models

from core.models import BaseModel


class Doctor(BaseModel):
	name = models.CharField(max_length=150)
	specialization = models.CharField(max_length=150)

	def __str__(self):
		return f"{self.name} - {self.specialization}"
