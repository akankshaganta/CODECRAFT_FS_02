# Employee Management API

A secure Employee Management web application built using **Django REST Framework** that allows **administrators** to perform full **CRUD (Create, Read, Update, Delete)** operations on employee records with proper **authentication** and **validation**.

---

## 🚀 Features

* Token-based Authentication
* Admin-protected Employee CRUD APIs
* Proper field-level validations
* Secure access to sensitive employee data
* RESTful API design

---

## 🛠 Tech Stack

* **Backend**: Python, Django, Django REST Framework
* **Authentication**: Token Authentication
* **Database**: SQLite (default)
* **API Testing**: Postman

---

## 📂 Project Structure

```
employee_management/
│
├── accounts/          # Authentication & token handling
├── employees/         # Employee CRUD logic
├── employee_management/  # Project settings
├── manage.py
└── requirements.txt
```

---

## 🔐 Authentication Flow

1. User logs in using username & password
2. Server generates an authentication token
3. Token must be sent in request headers for protected APIs

```
Authorization: Token <your_token_here>
```

---

## 📌 API Endpoints

### 🔑 Get Token

```
POST /api/token/
```

Body:

```json
{
  "username": "admin",
  "password": "adminpassword"
}
```

---

### 👨‍💼 Employees APIs (Admin Only)

| Method | Endpoint         | Description               |
| ------ | ---------------- | ------------------------- |
| GET    | /employees/      | List all employees        |
| POST   | /employees/      | Create a new employee     |
| GET    | /employees/<id>/ | Retrieve employee details |
| PUT    | /employees/<id>/ | Update employee           |
| DELETE | /employees/<id>/ | Delete employee           |

---

## ✅ Validations Implemented

* Unique email validation
* Salary must be a positive number
* Phone number length validation
* Required field checks

---

## 🧪 Testing the APIs

* APIs were tested using **Postman**
* Token passed via Authorization header
* Proper HTTP status codes verified (200, 201, 401, 403)

---

## ▶️ How to Run the Project

```bash
# Clone the repository
git clone <repo-url>

# Create virtual environment
python -m venv env

# Activate environment
env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start server
python manage.py runserver
```
---
