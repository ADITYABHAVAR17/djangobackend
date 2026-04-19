# Healthcare Backend

Modular monolith built with Django, Django REST Framework, PostgreSQL, and JWT auth.

## Documentation

- [Technical Guide](docs/TECHNICAL_GUIDE.md)
- [Non-Technical Guide](docs/NON_TECHNICAL_GUIDE.md)

## Structure

- `config/` core project settings
- `apps/` domain apps: accounts, patients, doctors, mappings
- `common/` shared utilities
- `core/` reusable base logic

## Key API Routes

- `POST /api/auth/register/`
- `POST /api/auth/login/`
- `GET|POST|PUT|DELETE /api/patients/`
- `GET|POST|PUT|DELETE /api/doctors/`
- `GET|POST|DELETE /api/mappings/`

## Environment

Copy `.env` with:

- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`

## Quick Start

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

For a local smoke test without PostgreSQL, set `USE_SQLITE=1` and run `python scripts/smoke_test_endpoints.py`.
