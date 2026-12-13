
from django.db import models
from django.core.validators import RegexValidator


class Student(models.Model):

    STATUS_CHOICES = [
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    mobile_validator = RegexValidator(
        regex=r'^[0-9]{10}$',
        message='Mobile number must contain exactly 10 digits.'
    )

    full_name = models.CharField(max_length=100)

    mobile_number = models.CharField(
        max_length=10,
        validators=[mobile_validator]
    )

    parents_mobile = models.CharField(
        max_length=10,
        validators=[mobile_validator]
    )

    friend_mobile = models.CharField(
        max_length=10,
        validators=[mobile_validator]
    )

    address = models.TextField()

    aadhaar_number = models.CharField(max_length=12)

    course = models.CharField(max_length=100)

    admission_date = models.DateField()

    deposit = models.DecimalField(max_digits=10, decimal_places=2)

    student_photo = models.ImageField(
        upload_to='student_photos/',
        null=True,
        blank=True
    )

    aadhaar_photo = models.ImageField(
        upload_to='aadhaar_photos/',
        null=True,
        blank=True
    )

    bed_number = models.PositiveSmallIntegerField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        blank=True,
        default=''
    )

    is_deleted = models.BooleanField(default=False)

    def __str__(self):
        return self.full_name
