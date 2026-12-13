# 🏠 Rudra Boys Hostel Management System

A web-based Hostel Management System developed using Python and Django to simplify student admissions and hostel administration.

## 📌 Project Overview

Rudra Boys Hostel Management System is designed to manage hostel student records, admissions, bed allocation, deposits, and administrative activities through a centralized dashboard.

The system provides a simple and responsive interface for students and administrators.

## ✨ Features

- Student Admission Form
- Student Photo and Aadhaar Card Upload
- Admin Login and Authentication
- Admin Dashboard
- Student Approval and Rejection
- Student Record Management
- Edit, Delete and Restore Student Records
- Bed Allocation Management (22 Beds)
- Total Students and Available Beds Calculation
- Total Deposit Calculation
- Excel Export
- PDF Export
- Responsive Design
- Secure Student Document Access

## 🛠️ Technologies Used

- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite
- Git
- GitHub

## 📂 Project Structure

```text
Rudra-Boys-Hostel-Management-System/
│
├── hostel/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── hostel_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/surajganeshpure/Rudra-Boys-Hostel-Management-System.git
```

### 2. Open Project Folder

```bash
cd Rudra-Boys-Hostel-Management-System
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Create .env File

Create a `.env` file in the project root directory.

Add:

```env
SECRET_KEY=your-secret-key
```

Generate a new secret key using Django's utility. Never use your private development SECRET_KEY in a public repository.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Create Admin Account

```bash
python manage.py createsuperuser
```

### 9. Run Development Server

```bash
python manage.py runserver
```

Open in your browser:

```text
http://127.0.0.1:8000/
```

Admin Panel:

```text
http://127.0.0.1:8000/admin/
```

## 🔐 Security

- Environment variables are used for SECRET_KEY.
- Database files are excluded from GitHub.
- Private student documents are not publicly accessible.
- Admin authentication protects administrative features.

## 👨‍💻 Developer

**Suraj Ganeshpure**

GitHub: https://github.com/surajganeshpure

LinkedIn: https://www.linkedin.com/in/surajganeshpure/

## 📄 License

This project is developed for learning and portfolio purposes.

## 📸 Project Screenshots

### 1. Home Page
![Home Page](screenshots/01-home.png)

### 2. Student Admission Form
![Admission Form](screenshots/02-admission.png)

### 3. Admin Login
![Admin Login](screenshots/03-admin-login.png)

### 4. Admin Dashboard
![Dashboard](screenshots/04-dashboard.png)

### 5. Student List
![Student List](screenshots/05-student-list.png)

### 6. Deleted Students
![Deleted Students](screenshots/06-deleted-students.png)