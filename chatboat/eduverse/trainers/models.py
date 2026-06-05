from django.db import models
from accounts.models import CustomUser
from students.models import Course


class Trainer(models.Model):

    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE
    )

    trainer_id = models.CharField(
        max_length=50,
        unique=True
    )

    specialization = models.CharField(
        max_length=200
    )

    qualification = models.CharField(
        max_length=200
    )

    experience = models.IntegerField()

    phone = models.CharField(
        max_length=15
    )

    joined_date = models.DateField(
        auto_now_add=True
    )

    profile_image = models.ImageField(
        upload_to='trainers/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username


class Batch(models.Model):

    batch_name = models.CharField(
        max_length=100
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.CASCADE
    )

    start_date = models.DateField()

    end_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('ACTIVE', 'ACTIVE'),
            ('COMPLETED', 'COMPLETED')
        ],
        default='ACTIVE'
    )
    
class StudyMaterial(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.CASCADE
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    file = models.FileField(
        upload_to='study_materials/'
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )
class LiveClass(models.Model):
    batch = models.ForeignKey(
        Batch,
        on_delete=models.CASCADE
    )

    topic = models.CharField(
        max_length=200
    )

    meeting_link = models.URLField()

    class_date = models.DateField()

    start_time = models.TimeField()

    end_time = models.TimeField()

    recording_link = models.URLField(
        blank=True,
        null=True
    )
class TrainerAssignment(models.Model):
    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    due_date = models.DateField()

    total_marks = models.IntegerField()


    def __str__(self):
        return self.title
    
class TrainerQuiz(models.Model):
    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    title = models.CharField(
        max_length=200
    )

    total_marks = models.IntegerField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title
    
    
class QuizQuestion(models.Model):
    quiz = models.ForeignKey(
        TrainerQuiz,
        on_delete=models.CASCADE
    )

    question = models.TextField()

    option_a = models.CharField(
        max_length=255
    )

    option_b = models.CharField(
        max_length=255
    )

    option_c = models.CharField(
        max_length=255
    )

    option_d = models.CharField(
        max_length=255
    )

    correct_answer = models.CharField(
        max_length=255
    )

    def __str__(self):
        return self.question
    
    
class Evaluation(models.Model):
    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.CASCADE
    )

    student_name = models.CharField(
        max_length=100
    )

    course_name = models.CharField(
        max_length=200
    )

    marks = models.IntegerField()

    remarks = models.TextField()

    evaluated_on = models.DateField(
        auto_now_add=True
    )

    def __str__(self):
        return self.student_name

    def __str__(self):
        return self.topic

    def __str__(self):
        return self.title

    def __str__(self):
        return self.batch_name