# 🏨 Hostel Management System

A web-based Hostel Management System developed using **Python, Django, HTML, CSS, and SQLite**. This project helps hostel administrators manage student admissions, student records, bed allocation, deposits, and dashboard information through a simple admin interface.

## 📌 Project Overview

The Hostel Management System is designed to simplify hostel administration and reduce manual record management.

It provides an admission form for students and an admin dashboard to manage student information, monitor available beds, and track deposits.

This project is developed as a portfolio project to demonstrate Django web development skills.

## ✨ Features

- **Student Admission:** Online admission application form.
- **Admin Authentication:** Secure admin login.
- **Admin Dashboard:** Displays important hostel statistics.
- **Student Management:** View and manage student records.
- **Bed Management:** Manage hostel bed allocation (22 beds).
- **Deposit Tracking:** View approved students' deposit details.
- **Edit Student:** Update student information.
- **Delete Student:** Move deleted records to a separate list.
- **Restore Student:** Restore previously deleted records.
- **Student Status:** Approve or reject student applications.
- **Responsive Design:** User-friendly interface for desktop, tablet, and mobile devices.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Django | Web Framework |
| HTML5 | Website Structure |
| CSS3 | Website Styling |
| SQLite | Database |
| Pillow | Image Processing |
| ReportLab | PDF Generation |
| WhiteNoise | Static File Management |
| Git & GitHub | Version Control |

## 📸 Project Screenshots

### 1. Home Page
![Home Page](screenshots/01-home.png)

### 2. Student Admission Form
![Admission Form](screenshots/02-admission.png)

### 3. Admin Login
![Admin Login](screenshots/03-admin-login.png)

### 4. Admin Dashboard
![Admin Dashboard](screenshots/04-dashboard.png)

### 5. Student List
![Student List](screenshots/05-student-list.png)

### 6. Deleted Students
![Deleted Students](screenshots/06-deleted-students.png)

## 📂 Project Structure

```text
Hostel-Management-System/
│
├── hostel/
│   ├── migrations/
│   ├── management/
│   ├── static/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── hostel_project/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── templates/
├── screenshots/
├── requirements.txt
├── manage.py
├── README.md
└── .gitignore
```

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/surajganeshpure/hostel-management-system.git
```

### 2. Open Project Folder

```bash
cd hostel-management-system
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create Admin Account

```bash
python manage.py createsuperuser
```

### 8. Run Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## 🔐 Admin Panel

The admin dashboard allows authorized administrators to manage student records and monitor hostel information.

Create your own admin account using the `createsuperuser` command.

**Note:** Do not publish admin passwords, SECRET_KEY values, environment files, or real student information.

## 🎯 Project Objectives

- Learn Django web application development.
- Understand CRUD operations.
- Implement authentication and authorization.
- Work with database models and migrations.
- Build responsive user interfaces.
- Understand Git and GitHub workflows.
- Develop a practical portfolio project.

## 👨‍💻 Developer

**Suraj Ganeshpure**

B.Sc. Computer Science Graduate

Skills:
- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite
- Git & GitHub

GitHub: [surajganeshpure](https://github.com/surajganeshpure)

## 📄 Disclaimer

This project is developed for educational and portfolio demonstration purposes. Do not use the public demo for storing real student personal information or sensitive records.

---

⭐ If you find this project interesting, feel free to explore the repository!
