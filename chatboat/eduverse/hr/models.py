from django.db import models
from accounts.models import CustomUser


class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Employee(models.Model):

    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE
    )

    employee_id = models.CharField(
        max_length=50,
        unique=True
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True
    )

    designation = models.CharField(
        max_length=100
    )

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    joining_date = models.DateField()

    phone = models.CharField(
        max_length=15
    )

    address = models.TextField()

    def __str__(self):
        return self.user.username


class Attendance(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    check_in = models.TimeField()

    check_out = models.TimeField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ('PRESENT', 'PRESENT'),
            ('ABSENT', 'ABSENT'),
            ('LEAVE', 'LEAVE')
        ]
    )

    def __str__(self):
        return self.employee.user.username


class LeaveRequest(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    leave_type = models.CharField(
        max_length=50
    )

    start_date = models.DateField()

    end_date = models.DateField()

    reason = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('PENDING', 'PENDING'),
            ('APPROVED', 'APPROVED'),
            ('REJECTED', 'REJECTED')
        ],
        default='PENDING'
    )

    def __str__(self):
        return self.employee.user.username


class Payroll(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    month = models.CharField(
        max_length=20
    )

    basic_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    bonus = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    deductions = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    net_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_date = models.DateField()

    def __str__(self):
        return f"{self.employee.user.username} - {self.month}"


class PerformanceReview(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    review_date = models.DateField()

    rating = models.IntegerField()

    comments = models.TextField()

    reviewer = models.CharField(
        max_length=100
    )

    def __str__(self):
        return self.employee.user.username


class EmployeeDocument(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    document_name = models.CharField(
        max_length=200
    )

    file = models.FileField(
        upload_to='employee_documents/'
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.document_name