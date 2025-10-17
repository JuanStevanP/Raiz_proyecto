# Flask Web Application Project

## Project Description
This is a Flask-based web application developed as part of a university project. The goal is to build a fully functional web platform that supports user authentication, CRUD operations, and database persistence using PostgreSQL.  

The application allows users to register, log in, and manage products. Each product has a unique slug for SEO-friendly URLs, and users can view product listings and details.

---

## Tech Stack
- **Python** 3.12+
- **Flask** 3.1.2
- **Flask-WTF** 1.2.2
- **Flask-Login** 0.6.3
- **Flask-SQLAlchemy** 3.1.1
- **PostgreSQL** with **psycopg 3.2.10**
- **python-slugify** 8.0.4
- **email-validator** 2.3.0

---

## Project Structure
Raiz_proyecto/
│
├── .venv/ # Virtual environment (ignored in Git)
├── src/
│ └── raiz_proyecto/
│ ├── init.py # App factory and configuration
│ ├── main.py
│ ├── app/
│ │ ├── models.py # Database models (User, Product)
│ │ ├── forms.py # Flask-WTF forms
│ │ ├── routes.py # Application routes
│ │ ├── static/ # CSS and JS files
│ │ └── templates/ # HTML templates
│
├── run.py # Entry point to run the app
├── pyproject.toml # Dependencies and project metadata
├── requirements.lock
├── .gitignore
└── README.md


---

## Installation Instructions
### 1. Clone the repository
```bash
---
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name 

2. Create a virtual environment
rye sync
Or use python -m venv .venv and then pip install -r requirements.txt if not using Rye.

3. Configure the database

Create a PostgreSQL database:
psql -U postgres
CREATE DATABASE your_database_name;

Update the database URL in your __init__.py:

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql+psycopg://username:password@localhost:5432/your_database_name'


4. Initialize the database

python
>>> from raiz_proyecto import create_app
>>> from raiz_proyecto.app.models import db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()

5. Run the development server
python run.py

The app will be available at: http://127.0.0.1:5000


6. Main Features

User registration and login with Flask-Login

Password hashing with Werkzeug

Form validation with Flask-WTF and email-validator

CRUD operations for Product entity

Unique slug generation with collision handling

Authenticated users can create products

Public product listing and detail pages

Error handling (404, duplicate email, etc.)

CSRF protection enabled


7. Routes Overview

| Route             | Method   | Auth Required | Description                 |
| ----------------- | -------- | ------------- | --------------------------- |
| `/`               | GET      | No            | Home page with product list |
| `/signup`         | GET/POST | No            | User registration           |
| `/login`          | GET/POST | No            | User login                  |
| `/logout`         | GET      | Yes           | Log out                     |
| `/product/new`    | GET/POST | Yes           | Create a new product        |
| `/product/<slug>` | GET      | No            | Product detail page         |


Security

CSRF protection enabled by Flask-WTF

Passwords are hashed using Werkzeug

Login required for protected routes

Safe redirections implemented

Unique email validation using email-validator
---