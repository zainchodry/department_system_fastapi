# Department System FastAPI

A comprehensive FastAPI-based department management system for managing employees, departments, attendance, and leave requests.

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Authentication](#authentication)
- [Database](#database)
- [Contributing](#contributing)
- [License](#license)

## Features

- **User Management**: Register, login, and manage user accounts
- **Employee Management**: Create, update, and manage employee records
- **Department Management**: Organize employees into departments
- **Attendance Tracking**: Record and monitor employee attendance
- **Leave Management**: Submit, approve, and track leave requests
- **User Profiles**: Maintain employee profile information
- **JWT Authentication**: Secure API endpoints with JWT tokens
- **Role-based Access Control**: Different access levels for different user roles

## Tech Stack

- **Framework**: FastAPI
- **Database**: SQLite (configurable to other databases)
- **ORM**: SQLAlchemy
- **Authentication**: JWT (JSON Web Tokens)
- **Validation**: Pydantic
- **Server**: Uvicorn

## Project Structure

```
department_system_fastapi/
├── app/
│   ├── config.py              # Application configuration
│   ├── database.py            # Database setup and connection
│   ├── main.py                # Application entry point
│   ├── models/                # Database models
│   │   ├── __init__.py
│   │   ├── attendance.py      # Attendance model
│   │   ├── department.py      # Department model
│   │   ├── employee.py        # Employee model
│   │   ├── leave.py           # Leave request model
│   │   ├── profile.py         # User profile model
│   │   └── user.py            # User model
│   ├── routes/                # API route handlers
│   │   ├── attendance.py      # Attendance endpoints
│   │   ├── auth.py            # Authentication endpoints
│   │   ├── departments.py     # Department endpoints
│   │   ├── employees.py       # Employee endpoints
│   │   └── leaves.py          # Leave endpoints
│   ├── schemas/               # Pydantic schemas for validation
│   │   ├── attendance.py
│   │   ├── department.py
│   │   ├── employee.py
│   │   ├── leave.py
│   │   ├── profile.py
│   │   └── user.py
│   └── utils/                 # Utility functions
│       └── jwt_handler.py     # JWT token handling
├── .gitignore
├── .env                       # Environment variables (not committed)
└── README.md
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Steps

1. **Clone the repository**

   ```bash
   git clone department_system_fastapi.git
   cd department_system_fastapi
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Create a `.env` file in the project root with the following variables:

```env
# Database
DATABASE_URL=sqlite:///./test.db

# JWT
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Application
DEBUG=True
HOST=0.0.0.0
PORT=8000
```

## Running the Application

### Development Mode

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### Interactive API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

### Authentication (`/api/auth`)

- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and receive JWT token
- `POST /api/auth/logout` - Logout user

### Users (`/api/users`)

- `GET /api/users` - Get all users (admin only)
- `GET /api/users/{user_id}` - Get user details
- `PUT /api/users/{user_id}` - Update user information
- `DELETE /api/users/{user_id}` - Delete user (admin only)

### Employees (`/api/employees`)

- `GET /api/employees` - Get all employees
- `GET /api/employees/{employee_id}` - Get employee details
- `POST /api/employees` - Create new employee (admin only)
- `PUT /api/employees/{employee_id}` - Update employee (admin only)
- `DELETE /api/employees/{employee_id}` - Delete employee (admin only)

### Departments (`/api/departments`)

- `GET /api/departments` - Get all departments
- `GET /api/departments/{department_id}` - Get department details
- `POST /api/departments` - Create new department (admin only)
- `PUT /api/departments/{department_id}` - Update department (admin only)
- `DELETE /api/departments/{department_id}` - Delete department (admin only)

### Attendance (`/api/attendance`)

- `GET /api/attendance` - Get attendance records
- `GET /api/attendance/{attendance_id}` - Get specific attendance record
- `POST /api/attendance` - Create attendance record
- `PUT /api/attendance/{attendance_id}` - Update attendance record
- `DELETE /api/attendance/{attendance_id}` - Delete attendance record

### Leave Requests (`/api/leaves`)

- `GET /api/leaves` - Get all leave requests
- `GET /api/leaves/{leave_id}` - Get specific leave request
- `POST /api/leaves` - Submit leave request
- `PUT /api/leaves/{leave_id}` - Update leave request (approve/reject)
- `DELETE /api/leaves/{leave_id}` - Delete leave request

### User Profiles (`/api/profiles`)

- `GET /api/profiles` - Get user profiles
- `GET /api/profiles/{profile_id}` - Get specific profile
- `POST /api/profiles` - Create profile
- `PUT /api/profiles/{profile_id}` - Update profile
- `DELETE /api/profiles/{profile_id}` - Delete profile

## Authentication

The API uses **JWT (JSON Web Tokens)** for authentication.

### How to authenticate:

1. **Register/Login** to get a JWT token:

   ```bash
   POST /api/auth/login
   {
     "email": "user@example.com",
     "password": "password123"
   }
   ```

2. **Use the token** in request headers:

   ```bash
   Authorization: Bearer <your-jwt-token>
   ```

3. **Token expiration** is set in `.env` (default: 30 minutes)

## Database

### Models

The application uses the following database models:

- **User**: Core user authentication and account information
- **Employee**: Employee details and employment information
- **Department**: Department information and hierarchy
- **Attendance**: Daily attendance records
- **Leave**: Leave request submissions and approvals
- **Profile**: Extended user profile information

### Database Migration

To create/update database tables:

```bash
python -c "from app.database import Base, engine; Base.metadata.create_all(bind=engine)"
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues, questions, or suggestions, please open an issue on the repository.

---

**Last Updated**: February 2026
