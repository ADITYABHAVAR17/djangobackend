from django.conf import settings
from django.db import models

from core.models import BaseModel


class Patient(BaseModel):
	name = models.CharField(max_length=150)
	age = models.PositiveIntegerField()
	created_by = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name="patients",
	)

	def __str__(self):
		return f"{self.name} ({self.age})"
