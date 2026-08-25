# Hannah Community Development Project

A beginner-friendly Django website for Hannah Community Development Project.

## Pages

- Home
- About
- Projects
- Project detail
- Team
- Django Admin

## Setup on Windows

```powershell
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 7000
```

Open:
- http://127.0.0.1:7000/
- http://127.0.0.1:7000/admin/

## Images and documents

Images uploaded through Django Admin are stored under `media/`.
Project gallery images and project documents are managed from the Project admin page.

The existing visual design/CSS was preserved and only the HTML behavior was converted to Django templates.
