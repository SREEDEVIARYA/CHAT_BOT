from django.contrib import admin
from .models import *

admin.site.register(Trainer)
admin.site.register(Batch)
admin.site.register(StudyMaterial)
admin.site.register(LiveClass)
admin.site.register(TrainerAssignment)
admin.site.register(TrainerQuiz)
admin.site.register(QuizQuestion)
admin.site.register(Evaluation)