CREATE DATABASE IF NOT EXISTS hms_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
-- Django migrations are the primary schema mechanism. After configuring hms_backend/.env:
-- cd hms_backend && python manage.py migrate && python manage.py seed_hms
