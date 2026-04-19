# Technical Guide

## Overview
This project is a modular monolith for a healthcare backend. It uses Django, Django REST Framework, PostgreSQL, and JWT authentication.

The codebase is organized by business domain so it can scale without becoming a single large app:

- `config/` for project settings and routing
- `apps/` for domain-specific business logic
- `common/` for shared helpers
- `core/` for reusable base models and mixins

## Domain Design

### Accounts
Handles user registration and login.

Main responsibilities:
- Register a user with name, email, and password
- Authenticate the user with JWT
- Return access and refresh tokens

Key files:
- `apps/accounts/serializers.py`
- `apps/accounts/services.py`
- `apps/accounts/views.py`
- `apps/accounts/urls.py`

### Patients
Stores patient records that belong to the authenticated user.

Model fields:
- `name`
- `age`
- `created_by`
- `created_at`
- `updated_at`

Ownership rule:
- Users only see and manage patients they created.

Key files:
- `apps/patients/models.py`
- `apps/patients/serializers.py`
- `apps/patients/services.py`
- `apps/patients/views.py`
- `apps/patients/permissions.py`

### Doctors
Stores doctor records.

Model fields:
- `name`
- `specialization`
- `created_at`
- `updated_at`

Key files:
- `apps/doctors/models.py`
- `apps/doctors/serializers.py`
- `apps/doctors/services.py`
- `apps/doctors/views.py`
- `apps/doctors/urls.py`

### Mappings
Represents the many-to-many relationship between patients and doctors.

Model fields:
- `patient`
- `doctor`
- `created_at`
- `updated_at`

Important rules:
- A patient and doctor pair can only be assigned once
- The mapping table has a unique constraint on `(patient, doctor)`
- A user can only assign doctors to patients they own

Key files:
- `apps/mappings/models.py`
- `apps/mappings/serializers.py`
- `apps/mappings/services.py`
- `apps/mappings/views.py`
- `apps/mappings/urls.py`

## API Endpoints

### Authentication
- `POST /api/auth/register/`
- `POST /api/auth/login/`

Register request:
```json
{
  "name": "Alice Tester",
  "email": "alice@example.com",
  "password": "StrongPass123"
}
```

Login request:
```json
{
  "email": "alice@example.com",
  "password": "StrongPass123"
}
```

Login and register responses return a standard envelope with:
- `success`
- `message`
- `data`

The `data` object contains:
- `refresh`
- `access`
- `user`

### Patients
- `GET /api/patients/`
- `POST /api/patients/`
- `GET /api/patients/{id}/`
- `PUT /api/patients/{id}/`
- `DELETE /api/patients/{id}/`

Create request:
```json
{
  "name": "John Doe",
  "age": 45
}
```

### Doctors
- `GET /api/doctors/`
- `POST /api/doctors/`
- `GET /api/doctors/{id}/`
- `PUT /api/doctors/{id}/`
- `DELETE /api/doctors/{id}/`

Create request:
```json
{
  "name": "Dr. Smith",
  "specialization": "Cardiology"
}
```

### Mappings
- `GET /api/mappings/`
- `POST /api/mappings/`
- `GET /api/mappings/{patient_id}/`
- `DELETE /api/mappings/{id}/`

Create mapping request:
```json
{
  "patient_id": 1,
  "doctor_id": 2
}
```

## Request Flow

1. Client registers or logs in.
2. The API returns JWT access and refresh tokens.
3. The client sends the access token in the `Authorization` header.
4. DRF authenticates the request with `JWTAuthentication`.
5. Views call service functions for business logic.
6. Serializers validate request and response data.
7. Models persist the data in PostgreSQL.

## Authentication and Authorization

Authentication uses `djangorestframework-simplejwt`.

Header format:
```http
Authorization: Bearer <token>
```

Permission strategy:
- Most endpoints require `IsAuthenticated`
- Patient access is restricted to the record owner
- Mapping creation and deletion are restricted to the owning patient

## Settings Layout

The project uses split settings:
- `config/settings/base.py`
- `config/settings/dev.py`
- `config/settings/prod.py`

Development starts from `config.settings.dev`.

Environment variables used by the project:
- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `USE_SQLITE` for local smoke tests

## Local Setup

1. Create and activate a virtual environment.
2. Install dependencies from `requirements.txt`.
3. Ensure PostgreSQL is running.
4. Set the variables in `.env`.
5. Run migrations.
6. Start the server.

Commands:
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Local Smoke Test

For endpoint testing without PostgreSQL, the project supports a temporary SQLite path:

```bash
set USE_SQLITE=1
python manage.py migrate --noinput
python scripts/smoke_test_endpoints.py
```

This is useful for quick validation of the API flow and response behavior.

## Response Format

Some views return the shared response envelope from `common/response.py`:

```json
{
  "success": true,
  "message": "...",
  "data": { ... }
}
```

Validation failures use DRF-style field errors, wrapped by the custom exception handler when applicable.

## Implementation Notes

- `services.py` holds business logic instead of views
- `core.models.BaseModel` provides timestamps
- `PatientDoctorMapping` enforces uniqueness at the database layer
- `common.pagination.DefaultPageNumberPagination` provides default paging for list endpoints
- The project currently uses the built-in Django user model rather than a custom user model

## Troubleshooting

- If Django cannot connect to PostgreSQL, verify the credentials in `.env`.
- If test requests fail with host errors, make sure `testserver` is allowed.
- If token generation warns about weak keys, use a longer `SECRET_KEY`.
- If imports fail in ad hoc scripts, run them from the project root or add the repo root to `sys.path`.
