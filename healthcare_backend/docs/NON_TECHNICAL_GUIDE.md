# Non-Technical Guide

## What This Project Does
This project is the backend for a healthcare application.

It helps the system:
- Register users
- Let users log in securely
- Store patient records
- Store doctor records
- Assign doctors to patients
- Keep data organized and protected

## Who Uses It
- Patients and doctors do not use this backend directly.
- It is used by the web app, mobile app, or API client that sits on top of it.
- Developers and testers use it to build and verify the healthcare system.

## Main Features

### 1. User Registration and Login
A new user can create an account with a name, email, and password.
After logging in, the system gives the user secure tokens so they can use protected features.

### 2. Patient Records
A logged-in user can create and manage patient records.
Each user can only see the patients they created.

### 3. Doctor Records
Logged-in users can create and manage doctor records.
Doctors can have a name and specialization.

### 4. Doctor Assignment
A patient can be linked to one or more doctors.
The system prevents the same doctor from being assigned to the same patient twice.

## Why the Project Is Organized This Way
The code is split into parts so it is easier to maintain:
- `accounts` handles login and registration
- `patients` handles patient data
- `doctors` handles doctor data
- `mappings` handles patient-doctor assignments
- `common` stores shared utilities
- `core` stores reusable base logic

This structure makes the project easier to understand, update, and grow later.

## How the System Protects Data
- Users must log in before using most features
- The system uses token-based security
- Users can only manage their own patient records
- Duplicate patient-doctor assignments are blocked automatically
- Data is stored in PostgreSQL for reliability

## How to Run It

### What You Need
- Python installed
- A virtual environment
- PostgreSQL installed and running

### Basic Steps
1. Install the Python dependencies.
2. Make sure the `.env` file has the right database settings.
3. Run the database migrations.
4. Start the server.
5. Use an API tool like Postman to test the endpoints.

### Common Commands
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## How to Test It
You can test the system with Postman, Insomnia, or any API client.

Suggested order:
1. Register a user
2. Log in
3. Copy the access token
4. Create a doctor
5. Create a patient
6. Link the doctor to the patient
7. View the patient and mapping lists

## What Success Looks Like
- A new user can register and log in
- A logged-in user can create patients and doctors
- A patient can be assigned to a doctor
- The same assignment cannot be created twice
- The data stays secure and separated by user

## For Non-Developers
If you are not coding, the important thing to know is this:
- The backend stores healthcare records
- It requires login to protect information
- It makes sure records are not mixed up between users
- It is designed so future frontends can connect to it safely
