# CarePoint Hospital Management System

A Django REST Framework and React hospital-management app with JWT login, role-aware dashboards, appointments, prescriptions, doctor schedules, and a Gemini-powered patient chat assistant.

## Prerequisites

- Python 3.10+ and Node.js 18+
- MySQL Server 8+

## Backend setup

1. Create the database with `mysql -u root -p < schema.sql`.
2. In `hms_backend`, copy `.env.example` to `.env` and set your MySQL credentials.
3. Create and activate a virtual environment, then run `pip install -r requirements.txt`.
4. Run `python manage.py makemigrations accounts doctors patients appointments chatbot`, then `python manage.py migrate`.
5. Run `python manage.py seed_hms` and `python manage.py runserver`.

**Add your `GEMINI_API_KEY` in `hms_backend/.env` before starting the server — chatbot will not work without it.** The rest of the booking assistant still gives a helpful fallback when Gemini is unavailable.

## Frontend setup

1. In `hms_frontend`, copy `.env.example` to `.env`.
2. Run `npm install`.
3. Run `npm start`, then open the address printed by Vite (normally `http://localhost:5173`).
4. Add that address to `CORS_ALLOWED_ORIGINS` in the backend `.env` if different from the sample value.

## Demo accounts

All seeded accounts use password `Demo@123`.

| Role | Email |
|---|---|
| Admin | admin@hms.local |
| Doctor | doctor@hms.local |
| Receptionist | reception@hms.local |
| Patient | patient@hms.local |

## API highlights

- `/api/auth/register/`, `/api/auth/login/`, `/api/auth/refresh/`
- `/api/doctors/`, `/api/departments/`, `/api/availability/`
- `/api/appointments/`, `/api/prescriptions/`, `/api/dashboard/`
- `POST /api/chatbot/message/` with `{ "message": "..." }`

For chatbot booking, include a department or exact doctor plus an ISO date and 24-hour time, for example: `Book cardiology 2026-09-01 10:00`.
