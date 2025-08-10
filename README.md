# University Management System (Django)

A Django-based **University Management System** that allows students and administrators to manage academic operations efficiently. This project includes role-based access, course management, student records, and notifications.

## Features
- **Authentication & Authorization**
  - Custom login & registration system
  - Role-based access control for students and admins
- **Student Management**
  - View & manage student profiles
  - Enroll in courses
- **Admin Dashboard**
  - Manage departments, courses, and students
  - Assign roles and permissions
- **Notifications System**
  - Automatic email notifications using **Celery** and **Django signals** 
- **Security & Middleware**
  - Custom middleware for access control
  - Secure password generation for new users

## Tech Stack
- **Backend:** Django, Django REST Framework
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite (can be switched to PostgreSQL/MySQL)
- **Background Tasks:** Celery
- **Authentication:** Django built-in authentication
