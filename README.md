# Healthcare Management API

A RESTful Healthcare Management API built using Django REST Framework and PostgreSQL. It allows users to register, authenticate, manage patient and doctor records, and assign doctors to patients securely using JWT authentication.

## Tech Stack

- **Backend:** Python, Django, Django REST Framework
- **Database:** PostgreSQL
- **Authentication:** JWT (Simple JWT)
- **Environment Variables:** django-environ

## Features

- User registration and JWT authentication.
- Create, view, update, and delete patient records.
- Create, view, update, and delete doctor records.
- Assign multiple doctors to patients.
- Retrieve doctors assigned to a specific patient.
- Prevent duplicate patient and doctor records.
- Prevent duplicate patient-doctor mappings.
- User-level data access and ownership protection.
- Input validation and error handling.

## Project Structure

```text
Healthcare-backend/
│
├── accounts/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── patients/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── doctors/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── mappings/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── manage.py
├── requirements.txt
├── .env
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Healthcare-backend
```

### 2. Create and activate a virtual environment

**Windows:**

```powershell
python -m venv healthcare-management
.\healthcare-management\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-django-secret-key
DEBUG=True

DB_NAME=your_database_name
DB_USER=your_postgresql_username
DB_PASSWORD=your_postgresql_password
DB_HOST=localhost
DB_PORT=5432
```

Make sure PostgreSQL is running and the database exists.

### 5. Apply migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

### 6. Start the development server

```powershell
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## API Endpoints
