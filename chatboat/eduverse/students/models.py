from django.db import models
from accounts.models import CustomUser


class Student(models.Model):

    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE
    )

    student_id = models.CharField(
        max_length=50,
        unique=True
    )

    phone = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )

    address = models.TextField(
        blank=True,
        null=True
    )

    date_of_birth = models.DateField(
        blank=True,
        null=True
    )

    qualification = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    joined_date = models.DateField(
        auto_now_add=True
    )

    profile_image = models.ImageField(
        upload_to='students/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username


class Course(models.Model):

    course_name = models.CharField(
        max_length=200
    )

    description = models.TextField()

    duration_months = models.IntegerField()

    fee = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return self.course_name


class Enrollment(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    enrolled_date = models.DateField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ('ACTIVE', 'ACTIVE'),
            ('COMPLETED', 'COMPLETED'),
            ('DROPPED', 'DROPPED')
        ],
        default='ACTIVE'
    )

    def __str__(self):
        return f"{self.student} - {self.course}"


class Attendance(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('PRESENT', 'PRESENT'),
            ('ABSENT', 'ABSENT')
        ]
    )

    def __str__(self):
        return f"{self.student} - {self.date}"


class Assignment(models.Model):

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    due_date = models.DateField()

    def __str__(self):
        return self.title


class AssignmentSubmission(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE
    )

    file = models.FileField(
        upload_to='assignments/'
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

    marks = models.IntegerField(
        default=0
    )

    def __str__(self):
        return f"{self.student} - {self.assignment}"


class Quiz(models.Model):

    title = models.CharField(
        max_length=200
    )

    total_marks = models.IntegerField()

    def __str__(self):
        return self.title


class QuizResult(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE
    )

    score = models.IntegerField()

    completed_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.student} - {self.quiz}"


class Certificate(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    certificate_file = models.FileField(
        upload_to='certificates/'
    )

    issued_date = models.DateField()

    def __str__(self):
        return f"{self.student} - {self.course}"