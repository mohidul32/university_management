University Management System
Description:
A platform for managing students, teachers, courses, exams, results, attendance, fees, and more — with different roles and permissions.

Main Features (and Backend Topics Covered)
1. Authentication & Authorization
Custom User model with roles: Admin, Teacher, Student


Role-based permissions (e.g., only teachers can upload grades)


Email verification & password reset


2. Database Models & Relationships
Student ↔ Course → Many-to-Many


Teacher ↔ Course → One-to-Many


Exam → ForeignKey to Course


Attendance → ForeignKey to Student and Course


3. Forms & Validation
Registration forms for students & teachers


Form validation for unique roll numbers, email formats, etc.


4. Advanced ORM Queries
Fetch students enrolled in a course


Calculate average grades per course


Generate student transcript (joining multiple tables)


5. Middleware
Track active academic year/session in each request


Restrict system access during maintenance mode


6. Signals
Create student profile automatically when a user with "student" role registers


Send welcome email on registration


Update GPA after a grade is added


7. File Handling
Upload profile pictures, assignments, study materials


Handle file downloads with permissions


8. REST API (DRF)
Endpoints for mobile app integration (attendance, results, timetable)


JWT authentication for APIs


9. Attendance & Results Management
Teachers mark attendance online


Automatic GPA calculation when all grades for a semester are entered


10. Payment & Fee Management
Track tuition fees, payment history, due alerts


Stripe/PayPal integration for online fee payment


11. Notifications
Email/SMS alerts for exam schedules, fee reminders


Real-time notifications (Django Channels) for urgent announcements


12. Background Tasks
Celery for sending bulk exam result notifications


Auto-generate and email fee invoices monthly


13. Admin Panel Customization
Custom filters (by semester, department, grade)


Export student data to CSV/Excel


14. Security
CSRF protection


Permission checks for each role


Prevent exam data edits after deadline


15. Deployment Skills
PostgreSQL in production


Media & static files handling (AWS S3 or local)


Nginx + Gunicorn setup

