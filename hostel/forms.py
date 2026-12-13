
from django import forms
from .models import Student
import re


class StudentAdmissionForm(forms.ModelForm):

    student_photo = forms.ImageField(
        required=True,
        label='Student Photo'
    )

    aadhaar_photo = forms.ImageField(
        required=True,
        label='Aadhaar Card Photo'
    )

    class Meta:
        model = Student

        fields = [
    'full_name',
    'mobile_number',
    'parents_mobile',
    'friend_mobile',
    'address',
    'aadhaar_number',
    'course',
    'admission_date',
    'deposit',
    'bed_number',
    'student_photo',
    'aadhaar_photo',
]

        widgets = {

            'mobile_number': forms.TextInput(attrs={
                'maxlength': '10',
                'minlength': '10',
                'pattern': '[0-9]{10}',
                'inputmode': 'numeric',
                'placeholder': 'Enter 10 Digit Mobile Number'
            }),

            'parents_mobile': forms.TextInput(attrs={
                'maxlength': '10',
                'minlength': '10',
                'pattern': '[0-9]{10}',
                'inputmode': 'numeric',
                'placeholder': 'Enter Parents Mobile Number'
            }),

            'friend_mobile': forms.TextInput(attrs={
                'maxlength': '10',
                'minlength': '10',
                'pattern': '[0-9]{10}',
                'inputmode': 'numeric',
                'placeholder': 'Enter Friend Mobile Number'
            }),

            'aadhaar_number': forms.TextInput(attrs={
                'maxlength': '12',
                'minlength': '12',
                'pattern': '[0-9]{12}',
                'inputmode': 'numeric',
                'placeholder': 'Enter 12 Digit Aadhaar Number'
            }),

            'admission_date': forms.DateInput(attrs={
                'type': 'date'
            }),

            'address': forms.Textarea(attrs={
                'rows': 3
            }),

            'deposit': forms.NumberInput(attrs={
                'placeholder': 'Enter Deposit Amount'
            }),

            'bed_number': forms.NumberInput(attrs={
                'min': '1',
                'max': '22',
                'step': '1',
                'placeholder': 'Enter Bed Number (1-22)'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['bed_number'].required = True

    def clean_bed_number(self):
        value = self.cleaned_data['bed_number']

        if value < 1 or value > 22:
            raise forms.ValidationError(
                'Bed Number must be between 1 and 22.'
            )

        return value

    def clean_mobile_number(self):
        value = self.cleaned_data['mobile_number']

        if not re.fullmatch(r'[0-9]{10}', value):
            raise forms.ValidationError(
                'Mobile number must contain exactly 10 digits.'
            )

        return value

    def clean_parents_mobile(self):
        value = self.cleaned_data['parents_mobile']

        if not re.fullmatch(r'[0-9]{10}', value):
            raise forms.ValidationError(
                'Parents mobile number must contain exactly 10 digits.'
            )

        return value

    def clean_friend_mobile(self):
        value = self.cleaned_data['friend_mobile']

        if not re.fullmatch(r'[0-9]{10}', value):
            raise forms.ValidationError(
                'Friend mobile number must contain exactly 10 digits.'
            )

        return value

    def clean_aadhaar_number(self):
        value = self.cleaned_data['aadhaar_number']

        if not re.fullmatch(r'[0-9]{12}', value):
            raise forms.ValidationError(
                'Aadhaar number must contain exactly 12 digits.'
            )

        return value