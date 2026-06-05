from django.db import models
from students.models import Student


class FeeStructure(models.Model):

    course_name = models.CharField(max_length=200)

    total_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    duration_months = models.IntegerField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.course_name


class StudentFee(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    fee_structure = models.ForeignKey(
        FeeStructure,
        on_delete=models.CASCADE
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    paid_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    balance_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ('PAID', 'PAID'),
            ('PENDING', 'PENDING'),
            ('PARTIAL', 'PARTIAL')
        ],
        default='PENDING'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.student.user.username


class Payment(models.Model):

    student_fee = models.ForeignKey(
        StudentFee,
        on_delete=models.CASCADE
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_date = models.DateField()

    payment_method = models.CharField(
        max_length=50,
        choices=[
            ('CASH', 'CASH'),
            ('UPI', 'UPI'),
            ('CARD', 'CARD'),
            ('BANK', 'BANK')
        ]
    )

    transaction_id = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    def __str__(self):
        return str(self.amount)


class EMI(models.Model):

    student_fee = models.ForeignKey(
        StudentFee,
        on_delete=models.CASCADE
    )

    installment_no = models.IntegerField()

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    due_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('PAID', 'PAID'),
            ('PENDING', 'PENDING')
        ],
        default='PENDING'
    )

    def __str__(self):
        return f"EMI-{self.installment_no}"


class Scholarship(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    scholarship_name = models.CharField(
        max_length=200
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    approved = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.scholarship_name