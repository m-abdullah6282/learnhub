# LearnHub - Learning Management System

A production-grade LMS built with Django, inspired by Udemy and Coursera.

## Tech Stack
- Python 3.14
- Django 6.0
- Django REST Framework
- JWT Authentication
- SQLite (Development)

## Features
- Custom User Model (Student/Instructor/Admin)
- Course Management
- Module & Lesson System
- Quiz System
- Enrollment & Progress Tracking
- Reviews & Ratings
- Wishlist & Certificates
- JWT Authentication

## Setup Instructions

### 1. Clone Repository
```bash
git clone https://github.com/username/learnhub.git
cd learnhub
```

### 2. Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Server
```bash
python manage.py runserver
```

## API Endpoints

### Authentication
| Method | URL | Description |
|--------|-----|-------------|
| POST | /users/register/ | Register new user |
| POST | /users/login/ | Login user |
| GET | /users/profile/ | Get user profile |
| POST | /api/token/ | Get JWT tokens |
| POST | /api/token/refresh/ | Refresh JWT token |

### Courses
| Method | URL | Description |
|--------|-----|-------------|
| POST | /courses/create/ | Create new course |

## Project Structure
```
learnhub/
├── users/          # User management
├── courses/        # Course management  
├── enrollments/    # Enrollment & Progress
├── quizzes/        # Quiz system
└── learnhub/       # Project settings
```