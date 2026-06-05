from django.db import models
from students.models import Student


class Company(models.Model):

    company_name = models.CharField(max_length=200)

    industry = models.CharField(max_length=200)

    location = models.CharField(max_length=200)

    website = models.URLField(blank=True, null=True)

    contact_person = models.CharField(max_length=200)

    contact_email = models.EmailField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.company_name


class PlacementProfile(models.Model):

    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE
    )

    skills = models.TextField()

    github_link = models.URLField(
        blank=True,
        null=True
    )

    linkedin_link = models.URLField(
        blank=True,
        null=True
    )

    portfolio_link = models.URLField(
        blank=True,
        null=True
    )

    resume = models.FileField(
        upload_to='resumes/'
    )

    ats_score = models.IntegerField(
        default=0
    )

    placement_status = models.CharField(
        max_length=20,
        choices=[
            ('AVAILABLE', 'AVAILABLE'),
            ('PLACED', 'PLACED')
        ],
        default='AVAILABLE'
    )

    def __str__(self):
        return self.student.user.username


class JobPosting(models.Model):

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE
    )

    job_title = models.CharField(max_length=200)

    job_description = models.TextField()

    required_skills = models.TextField()

    salary_package = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    last_date = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.job_title


class JobApplication(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        JobPosting,
        on_delete=models.CASCADE
    )

    applied_date = models.DateField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ('APPLIED', 'APPLIED'),
            ('SHORTLISTED', 'SHORTLISTED'),
            ('REJECTED', 'REJECTED'),
            ('SELECTED', 'SELECTED')
        ],
        default='APPLIED'
    )

    def __str__(self):
        return self.student.user.username


class Interview(models.Model):

    application = models.ForeignKey(
        JobApplication,
        on_delete=models.CASCADE
    )

    interview_date = models.DateField()

    interview_time = models.TimeField()

    interview_mode = models.CharField(
        max_length=50,
        choices=[
            ('ONLINE', 'ONLINE'),
            ('OFFLINE', 'OFFLINE')
        ]
    )

    remarks = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return str(self.application)


class PlacementOffer(models.Model):

    application = models.OneToOneField(
        JobApplication,
        on_delete=models.CASCADE
    )

    offered_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    joining_date = models.DateField()

    offer_status = models.CharField(
        max_length=20,
        choices=[
            ('ACCEPTED', 'ACCEPTED'),
            ('REJECTED', 'REJECTED'),
            ('PENDING', 'PENDING')
        ],
        default='PENDING'
    )

    def __str__(self):
        return self.application.student.user.username