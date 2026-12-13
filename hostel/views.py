from django.contrib.auth import logout
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from io import BytesIO
from django.http import HttpResponse
from openpyxl import Workbook
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum
from django.contrib import messages
from django.shortcuts import render, redirect

from .models import Student
from .forms import StudentAdmissionForm


def home(request):
    return render(request, 'hostel/home.html')


def admission(request):

    if request.method == 'POST':
        form = StudentAdmissionForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your admission application has been submitted successfully! Our admin team will review your application. Thank you for choosing Rudra Boys Hostel."
            )

            return redirect('home')

    else:
        form = StudentAdmissionForm()

    return render(
        request,
        'hostel/admission.html',
        {'form': form}
    )
@staff_member_required(login_url='/admin/login/')
def dashboard(request):

    total_beds = 22

    approved_students = Student.objects.filter(
        status='Approved',
        is_deleted=False
    ).order_by('bed_number')

    total_students = approved_students.count()

    available_beds = total_beds - total_students

    total_deposit = approved_students.aggregate(
        total=Sum('deposit')
    )['total'] or 0

    context = {
        'total_beds': total_beds,
        'total_students': total_students,
        'available_beds': available_beds,
        'total_deposit': total_deposit,
        'students': approved_students,
    }

    return render(
        request,
        'hostel/dashboard.html',
        context
    )

@staff_member_required(login_url='/admin/login/')
def delete_student(request, student_id):

    if request.method == 'POST':

        student = Student.objects.get(
            id=student_id,
            is_deleted=False
        )

        student.is_deleted = True
        student.save()

        messages.success(
            request,
            f'{student.full_name} has been deleted successfully.'
        )

    return redirect('dashboard')

@staff_member_required(login_url='/admin/login/')
def deleted_students(request):

    students = Student.objects.filter(
        is_deleted=True
    ).order_by('-id')

    context = {
        'students': students
    }

    return render(
        request,
        'hostel/deleted_students.html',
        context
    )
@staff_member_required(login_url='/admin/login/')
def restore_student(request, student_id):

    if request.method == 'POST':

        student = Student.objects.get(
            id=student_id,
            is_deleted=True
        )

        student.is_deleted = False
        student.save()

        messages.success(
            request,
            f'{student.full_name} has been restored successfully.'
        )

    return redirect('deleted_students')

@staff_member_required(login_url='/admin/login/')
def download_students_excel(request):

    students = Student.objects.all().order_by('id')

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Student Records"

    # Excel Header
    headers = [
        'Student Name',
        'Mobile Number',
        'Parents Mobile',
        'Friend Mobile',
        'Address',
        'Course',
        'Admission Date',
        'Deposit',
        'Bed Number',
        'Status',
        'Deleted'
    ]

    sheet.append(headers)

    # Student Records
    for student in students:

        sheet.append([
            student.full_name,
            student.mobile_number,
            student.parents_mobile,
            student.friend_mobile,
            student.address,
            student.course,
            student.admission_date.strftime('%d-%m-%Y'),
            float(student.deposit),
            student.bed_number,
            student.status,
            'Yes' if student.is_deleted else 'No'
        ])

    # Download Response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = 'attachment; filename="Rudra_Hostel_Students.xlsx"'

    workbook.save(response)

    return response


@staff_member_required(login_url='/admin/login/')
def download_students_pdf(request):

    students = Student.objects.all().order_by('id')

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
    'Status',
    'Deleted'
]]

    for index, student in enumerate(students, start=1):
        data.append([
            index,
            student.full_name,
            student.mobile_number,
            student.course, 
            student.bed_number or '-',
            str(student.deposit),
            student.admission_date.strftime('%d-%m-%Y'),
            student.status or '-',
            'Yes' if student.is_deleted else 'No'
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
        'attachment; filename="Rudra_Hostel_Students.pdf"'
    )

    return response


@staff_member_required(login_url='/admin/login/')
def view_student_document(request, student_id, document_type):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    if document_type == 'student':
        document = student.student_photo

    elif document_type == 'aadhaar':
        document = student.aadhaar_photo

    else:
        raise Http404("Document not found.")

    if not document:
        raise Http404("Document not available.")

    try:
        file = document.open('rb')
    except (FileNotFoundError, OSError):
        raise Http404("Document not available.")

    return FileResponse(
        file,
        content_type='image/jpeg'
    )

def custom_logout(request):

    logout(request)

    return redirect('/admin/login/')