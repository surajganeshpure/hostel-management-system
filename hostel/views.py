from django.shortcuts import render, redirect
from django.http import HttpResponse, Http404
from django.contrib import messages

from openpyxl import Workbook
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle

from io import BytesIO


# =====================================
# DEMO STUDENTS - APPROVED STUDENTS
# =====================================

DEMO_STUDENTS = [
    {
        'id': 1, 'full_name': 'Rahul Sharma',
        'mobile_number': '9876543210',
        'course': 'B.Sc Computer Science',
        'bed_number': 1, 'deposit': 5000,
        'admission_date': '10-06-2026',
        'status': 'Approved',
        'student_photo': None, 'aadhaar_photo': None,
    },
    {
        'id': 2, 'full_name': 'Amit Patil',
        'mobile_number': '9876501234',
        'course': 'BCA',
        'bed_number': 2, 'deposit': 6000,
        'admission_date': '15-06-2026',
        'status': 'Approved',
        'student_photo': None, 'aadhaar_photo': None,
    },
    {
        'id': 3, 'full_name': 'Rohit Verma',
        'mobile_number': '9876512345',
        'course': 'B.Tech',
        'bed_number': 3, 'deposit': 5500,
        'admission_date': '20-06-2026',
        'status': 'Approved',
        'student_photo': None, 'aadhaar_photo': None,
    },
    {
        'id': 4, 'full_name': 'Karan Singh',
        'mobile_number': '9876523456',
        'course': 'B.Com',
        'bed_number': 4, 'deposit': 4500,
        'admission_date': '22-06-2026',
        'status': 'Approved',
        'student_photo': None, 'aadhaar_photo': None,
    },
    {
        'id': 5, 'full_name': 'Sagar Deshmukh',
        'mobile_number': '9876534567',
        'course': 'BCA',
        'bed_number': 5, 'deposit': 5500,
        'admission_date': '25-06-2026',
        'status': 'Approved',
        'student_photo': None, 'aadhaar_photo': None,
    },
    {
        'id': 6, 'full_name': 'Vikas Jadhav',
        'mobile_number': '9876545678',
        'course': 'MCA',
        'bed_number': 6, 'deposit': 6000,
        'admission_date': '01-07-2026',
        'status': 'Approved',
        'student_photo': None, 'aadhaar_photo': None,
    },
    {
        'id': 7, 'full_name': 'Akash More',
        'mobile_number': '9876556789',
        'course': 'B.Sc IT',
        'bed_number': 7, 'deposit': 5000,
        'admission_date': '05-07-2026',
        'status': 'Approved',
        'student_photo': None, 'aadhaar_photo': None,
    },
    {
        'id': 8, 'full_name': 'Nikhil Pawar',
        'mobile_number': '9876567890',
        'course': 'B.Tech',
        'bed_number': 8, 'deposit': 6500,
        'admission_date': '10-07-2026',
        'status': 'Approved',
        'student_photo': None, 'aadhaar_photo': None,
    },
    {
        'id': 9, 'full_name': 'Pratik Shinde',
        'mobile_number': '9876578901',
        'course': 'BCA',
        'bed_number': 9, 'deposit': 5000,
        'admission_date': '15-07-2026',
        'status': 'Approved',
        'student_photo': None, 'aadhaar_photo': None,
    },
    {
        'id': 10, 'full_name': 'Omkar Kulkarni',
        'mobile_number': '9876589012',
        'course': 'B.Sc Computer Science',
        'bed_number': 10, 'deposit': 6000,
        'admission_date': '20-07-2026',
        'status': 'Approved',
        'student_photo': None, 'aadhaar_photo': None,
    },
]


# =====================================
# DEMO DELETED STUDENTS
# =====================================

DELETED_DEMO_STUDENTS = [
    {
        'id': 11,
        'full_name': 'Manish Gupta',
        'mobile_number': '9876590123',
        'course': 'BCA',
        'bed_number': 11,
        'deposit': 5000,
        'admission_date': '25-07-2026',
    },
    {
        'id': 12,
        'full_name': 'Deepak Yadav',
        'mobile_number': '9876591234',
        'course': 'B.Com',
        'bed_number': 12,
        'deposit': 4500,
        'admission_date': '28-07-2026',
    },
]


# =====================================
# HOME PAGE
# =====================================

def home(request):
    return render(request, 'hostel/home.html')


# =====================================
# ADMISSION PAGE - DEMO ONLY
# =====================================

def admission(request):

    if request.method == 'POST':
        messages.info(
            request,
            'This is a portfolio demo. Admission data is not saved.'
        )
        return redirect('admission')

    from .forms import StudentAdmissionForm

    form = StudentAdmissionForm()

    return render(
        request,
        'hostel/admission.html',
        {'form': form}
    )


# =====================================
# ADMIN DASHBOARD - DEMO MODE
# =====================================

def dashboard(request):

    total_beds = 22

    students = DEMO_STUDENTS

    total_students = len(students)

    available_beds = total_beds - total_students

    total_deposit = sum(
        student['deposit'] for student in students
    )

    context = {
        'total_beds': total_beds,
        'total_students': total_students,
        'available_beds': available_beds,
        'total_deposit': total_deposit,
        'students': students,
    }

    return render(
        request,
        'hostel/dashboard.html',
        context
    )


# =====================================
# DELETE STUDENT - DEMO ONLY
# =====================================

def delete_student(request, student_id):

    messages.info(
        request,
        'Delete action is disabled in Portfolio Demo Mode.'
    )

    return redirect('dashboard')


# =====================================
# DELETED STUDENTS
# =====================================

def deleted_students(request):

    context = {
        'students': DELETED_DEMO_STUDENTS
    }

    return render(
        request,
        'hostel/deleted_students.html',
        context
    )


# =====================================
# RESTORE STUDENT - DEMO ONLY
# =====================================

def restore_student(request, student_id):

    messages.info(
        request,
        'Restore action is disabled in Portfolio Demo Mode.'
    )

    return redirect('deleted_students')


# =====================================
# EXCEL DOWNLOAD
# =====================================

def download_students_excel(request):

    workbook = Workbook()

    sheet = workbook.active
    sheet.title = "Demo Student Records"

    headers = [
        'Student Name',
        'Mobile Number',
        'Course',
        'Bed Number',
        'Deposit',
        'Admission Date',
        'Status'
    ]

    sheet.append(headers)

    for student in DEMO_STUDENTS:

        sheet.append([
            student['full_name'],
            student['mobile_number'],
            student['course'],
            student['bed_number'],
            student['deposit'],
            student['admission_date'],
            student['status']
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = (
        'attachment; filename="Hostel_Demo_Students.xlsx"'
    )

    workbook.save(response)

    return response


# =====================================
# PDF DOWNLOAD
# =====================================

def download_students_pdf(request):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4)
    )

    data = [[
        'Sr. No.',
        'Name',
        'Mobile',
        'Course',
        'Bed',
        'Deposit',
        'Date',
        'Status'
    ]]

    for index, student in enumerate(DEMO_STUDENTS, start=1):

        data.append([
            index,
            student['full_name'],
            student['mobile_number'],
            student['course'],
            student['bed_number'],
            str(student['deposit']),
            student['admission_date'],
            student['status']
        ])

    table = Table(data, repeatRows=1)

    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))

    document.build([table])

    buffer.seek(0)

    response = HttpResponse(
        buffer.getvalue(),
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename="Hostel_Demo_Students.pdf"'
    )

    return response


# =====================================
# STUDENT DOCUMENT - DEMO MODE
# =====================================

def view_student_document(request, student_id, document_type):

    raise Http404("Documents are not available in Portfolio Demo Mode.")


# =====================================
# LOGOUT
# =====================================

def custom_logout(request):

    return redirect('home')