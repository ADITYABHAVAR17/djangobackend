import os
import sys
from pathlib import Path
from uuid import uuid4

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")
os.environ.setdefault("USE_SQLITE", "1")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import django

django.setup()

from apps.mappings.models import PatientDoctorMapping
from rest_framework.test import APIClient


client = APIClient()
unique_suffix = uuid4().hex[:8]
email = f"alice+{unique_suffix}@example.com"


def payload_value(response, key):
    body = response.json()
    if isinstance(body, dict) and "data" in body and isinstance(body["data"], dict):
        return body["data"][key]
    return body[key]

register_response = client.post(
    "/api/auth/register/",
    {
        "name": "Alice Tester",
        "email": email,
        "password": "StrongPass123",
    },
    format="json",
)
print("REGISTER", register_response.status_code, register_response.json())

login_response = client.post(
    "/api/auth/login/",
    {
        "email": email,
        "password": "StrongPass123",
    },
    format="json",
)
print("LOGIN", login_response.status_code, login_response.json())
access = login_response.json()["data"]["access"]
client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")

doctor_response = client.post(
    "/api/doctors/",
    {
        "name": "Dr. Smith",
        "specialization": "Cardiology",
    },
    format="json",
)
print("DOCTOR_CREATE", doctor_response.status_code, doctor_response.json())
doctor_id = payload_value(doctor_response, "id")

patient_response = client.post(
    "/api/patients/",
    {
        "name": "John Doe",
        "age": 45,
    },
    format="json",
)
print("PATIENT_CREATE", patient_response.status_code, patient_response.json())
patient_id = payload_value(patient_response, "id")

patients_list = client.get("/api/patients/")
print("PATIENTS_LIST", patients_list.status_code, patients_list.json())

doctors_list = client.get("/api/doctors/")
print("DOCTORS_LIST", doctors_list.status_code, doctors_list.json())

mapping_response = client.post(
    "/api/mappings/",
    {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
    },
    format="json",
)
print("MAPPING_CREATE", mapping_response.status_code, mapping_response.json())
mapping_id = payload_value(mapping_response, "id")

mapping_list = client.get(f"/api/mappings/{patient_id}/")
print("MAPPING_BY_PATIENT", mapping_list.status_code, mapping_list.json())

duplicate_response = client.post(
    "/api/mappings/",
    {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
    },
    format="json",
)
print("MAPPING_DUPLICATE", duplicate_response.status_code, duplicate_response.json())

delete_response = client.delete(f"/api/mappings/{mapping_id}/")
delete_body = delete_response.content.decode() if delete_response.content else "<no content>"
print("MAPPING_DELETE", delete_response.status_code, delete_body)
print("MAPPING_COUNT", PatientDoctorMapping.objects.count())
