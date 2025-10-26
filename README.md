# CollegeAdmission (Full CRUD + Chatbot)
## What's included
- Django project with app `admission`.
- Full CRUD for Student admissions (Add, Edit, Delete, List).
- Client-side rule-based Chatbot (no external AI).
- Bootstrap 4 responsive UI.
- SQLite database (migrations create db.sqlite3).

## Run locally
1. Create virtualenv and activate:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```
2. Install Django:
   ```bash
   pip install Django
   ```
   or
   ```bash
   pip install -r requirements.txt
   ```
3. Apply migrations and run:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py runserver
   ```
4. Open: http://127.0.0.1:8000/

## Notes
- For production, set DEBUG=False and configure SECRET_KEY and ALLOWED_HOSTS.
- To create superuser:
  ```bash
  python manage.py createsuperuser
  ```
