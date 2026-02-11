# Society Management System

## Overview

The Society Management System is a Django-based web application designed to manage residential societies efficiently. It provides role-based access for Admin, Owner, and Tenant, allowing them to manage flats, societies, and maintenance bills.

This project demonstrates Django authentication, database relationships, and role-based access control.

---

## Technology Stack

- Backend: Python 3, Django
- Database: SQLite
- Frontend: HTML, Tailwind CSS
- Authentication: Django built-in authentication

---

## User Roles and Features

### Admin
- Login securely
- Create and manage societies
- Create flats and assign owners and tenants
- Create and manage maintenance bills
- Activate and deactivate users

### Owner
- Login securely
- View assigned flat details
- View society information
- View maintenance bills and status

### Tenant
- Login securely
- View assigned flat details
- View society information
- View maintenance bills

---

## Setup Instructions

### 1. Clone repository

```bash
git clone https://github.com/Ajay2120030/society-management-system.git

```

### 2. Navigate to project folder

```bash
cd society-management-system
```

### 3. Install dependencies

```bash
pip install django
```

### 4. Run migrations (optional if db.sqlite3 exists)

```bash
python manage.py migrate
```

### 5. Run development server

```bash
python manage.py runserver
```

### 6. Open in browser

```
http://127.0.0.1:8000/
```

---

## Admin Login Credentials

```
Username: admin
Password: admin123
```

Admin Panel:

```
http://127.0.0.1:8000/admin/
```

---

## Email Functionality

This project uses Django console email backend. When admin creates a user, login credentials are displayed in the terminal.

---

## Project Structure

```
society-management-system
│
├── core/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── society_management/
│   ├── settings.py
│   ├── urls.py
│
├── manage.py
├── db.sqlite3
└── README.md
```

---

## Assumptions

- Admin creates Owner and Tenant accounts  
- Users cannot self-register  
- SQLite is used for simplicity  
- Payment gateway is not implemented  
- Email sending is simulated using console backend  

---

## Future Improvements

- Online payment integration  
- Email notifications  
- User profile management  
- REST API integration  
- Dashboard analytics  

---

## Author

Ajay  
Society Management System using Django
