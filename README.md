# Quizportal_1.1
# Django Quiz Portal [ last update ]

A simple Quiz Portal built with **Python, Django, Bootstrap 5**, and Django's built-in authentication system.

The project is designed to keep the code simple and beginner-friendly. It uses **Function-Based Views (FBV)** and does not use JavaScript.

## Features

* User Registration
* User Login and Logout
* Custom User Model using `AbstractUser`
* Email, username, and password
* Django Admin Panel
* Create quizzes from Admin Panel
* Add questions with 4 options
* Select correct answer from 1–4
* One question per page
* Next/Submit button
* Automatic score calculation
* Percentage calculation
* Correct and wrong answer count
* Django Messages Framework
* Top 5 Leaderboard
* Bootstrap 5 responsive UI
* No JavaScript

## Technologies

* Python
* Django
* SQLite
* HTML
* Bootstrap 5
* Django Template Language

## Project Structure

```text
quizportal/
│
├── manage.py
│
├── quizportal/
│   ├── settings.py
│   ├── urls.py
│   └── __init__.py
│
└── quiz/
    ├── admin.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    │
    ├── migrations/
    │
    └── templates/
        ├── home.html
        ├── quiz.html
        ├── question.html
        ├── result.html
        ├── leaderboard.html
        │
        └── registration/
            ├── login.html
            └── register.html
```

## Models

### User

Custom user model based on Django's `AbstractUser`.

Main fields:

* Username
* Email
* Password
* Best Score

### Quiz

Stores quiz information.

* Title
* Description

### Question

Stores questions and their options.

* Quiz
* Question
* Option 1
* Option 2
* Option 3
* Option 4
* Correct Answer

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/django-quiz-portal.git
cd django-quiz-portal
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 4. Install Django

```bash
pip install django
```

### 5. Configure the custom user model

Make sure `settings.py` contains:

```python
AUTH_USER_MODEL = "quiz.User"
```

Also add the quiz app:

```python
INSTALLED_APPS = [
    ...
    "quiz",
]
```

### 6. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create an admin user

```bash
python manage.py createsuperuser
```

Follow the instructions in the terminal.

### 8. Start the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

Admin panel:

```text
http://127.0.0.1:8000/admin/
```

## How to Use

### Admin

1. Login to `/admin/`
2. Create a Quiz
3. Add Questions
4. Add four options
5. Set the correct answer from 1–4

### User

1. Register an account
2. Login
3. Select a quiz
4. Start the quiz
5. Answer each question
6. Click **Next**
7. Submit the final question
8. View the result
9. Check the leaderboard

## Quiz Flow

```text
Register
   ↓
Login
   ↓
Select Quiz
   ↓
Start Quiz
   ↓
Question 1
   ↓
Question 2
   ↓
Question 3
   ↓
...
   ↓
Submit
   ↓
Result
   ↓
Leaderboard
```

## Score Calculation

The score is calculated based on the number of correct answers.

```text
Percentage = (Correct Answers / Total Questions) × 100
```

The user's highest score is stored as `best_score` and is used for the leaderboard.

## Screens

The project contains the following pages:

* Home
* Register
* Login
* Quiz Start
* Question
* Result
* Leaderboard
* Django Admin

## Future Improvements

Possible improvements for future versions:

* Quiz categories
* Timer
* Multiple quiz attempts
* Detailed result history
* User profile
* Quiz-wise leaderboard
* Difficulty levels
* Pagination
* PostgreSQL database
* REST API with Django REST Framework

## License

This project is created for learning and educational purposes.

