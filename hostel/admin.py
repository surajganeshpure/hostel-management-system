from django.http import HttpResponseRedirect
from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django import forms
from .models import Student


class StudentAdminForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = '__all__'

        widgets = {
            'mobile_number': forms.TextInput(attrs={
                'maxlength': '10',
                'minlength': '10',
                'inputmode': 'numeric',
            }),

            'parents_mobile': forms.TextInput(attrs={
                'maxlength': '10',
                'minlength': '10',
                'inputmode': 'numeric',
            }),

            'friend_mobile': forms.TextInput(attrs={
                'maxlength': '10',
                'minlength': '10',
                'inputmode': 'numeric',
            }),
        }


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    form = StudentAdminForm

    list_display = (
        'full_name',
        'mobile_number',
        'bed_number',
        'course',
        'deposit',
        'status',
        'edit_button',
    )

    list_filter = ('status',)

    search_fields = (
        'full_name',
        'mobile_number',
    )

    actions = ['approve_students', 'reject_students']

    def edit_button(self, obj):
        url = reverse(
            'admin:hostel_student_change',
            args=[obj.pk]
        )

        return format_html(
            '<a class="button" href="{}">Edit</a>',
            url
        )

    edit_button.short_description = 'Action'

    @admin.action(description='Approve selected students')
    def approve_students(self, request, queryset):
        queryset.update(status='Approved')

    @admin.action(description='Reject selected students')
    def reject_students(self, request, queryset):
        queryset.update(status='Rejected')

    def response_change(self, request, obj):
        return HttpResponseRedirect(reverse('dashboard'))