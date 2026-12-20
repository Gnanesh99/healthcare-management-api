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

All endpoints except registration and login require JWT authentication.

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register a new user |
| POST | `/api/auth/login/` | Obtain JWT access and refresh tokens |
| POST | `/api/auth/refresh/` | Refresh access token |

### Patients

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/patients/` | Create a patient |
| GET | `/api/patients/` | List patients |
| GET | `/api/patients/<id>/` | Retrieve a patient |
| PUT | `/api/patients/<id>/` | Update a patient |
| DELETE | `/api/patients/<id>/` | Delete a patient |

### Doctors

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/doctors/` | Create a doctor |
| GET | `/api/doctors/` | List doctors |
| GET | `/api/doctors/<id>/` | Retrieve a doctor |
| PUT | `/api/doctors/<id>/` | Update a doctor |
| DELETE | `/api/doctors/<id>/` | Delete a doctor |

### Patient-Doctor Mappings

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/mappings/` | Assign a doctor to a patient |
| GET | `/api/mappings/` | List all mappings |
| GET | `/api/mappings/<patient_id>/` | Get doctors assigned to a patient |
| DELETE | `/api/mappings/<id>/` | Delete a mapping |

## Authentication

The API uses JWT authentication.

1. Register using `/api/auth/register/`.
2. Login using `/api/auth/login/`.
3. Copy the access token from the response.
4. Include it in the Authorization header for protected requests.

```text
Authorization: Bearer <access_token>
```

## Security

- Passwords are securely hashed using Django's authentication system.
- JWT authentication protects API endpoints.
- Users can only access their own patient, doctor, and mapping records.
- Patient and doctor ownership is assigned automatically from the authenticated user.
- Cross-user patient-doctor assignments are rejected.
- Sensitive configuration values are stored in environment variables.

## Testing

The APIs can be tested using Postman or any REST API client.

Test the following:

- User registration and login.
- Patient and doctor CRUD operations.
- Patient-doctor assignment and retrieval.
- Duplicate record prevention.
- Unauthorized access rejection.
- User-level data isolation.

## License

This project was developed as a healthcare management backend application.
