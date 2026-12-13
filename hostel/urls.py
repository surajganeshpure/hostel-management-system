from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admission/', views.admission, name='admission'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path(
        'delete-student/<int:student_id>/',
        views.delete_student,
        name='delete_student'
    ),

    path(
        'deleted-students/',
        views.deleted_students,
        name='deleted_students'
    ),

    path(
        'restore-student/<int:student_id>/',
        views.restore_student,
        name='restore_student'
    ),

    path(
        'download-students-excel/',
        views.download_students_excel,
        name='download_students_excel'
    ),
    
path(
    'download-students-pdf/',
    views.download_students_pdf,
    name='download_students_pdf'
),

path(
    'student-document/<int:student_id>/<str:document_type>/',
    views.view_student_document,
    name='view_student_document'
),
]