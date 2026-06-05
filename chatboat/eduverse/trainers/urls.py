from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()

router.register('trainers', TrainerViewSet)
router.register('batches', BatchViewSet)
router.register('materials', StudyMaterialViewSet)
router.register('live-classes', LiveClassViewSet)
router.register('assignments', TrainerAssignmentViewSet)
router.register('quizzes', TrainerQuizViewSet)
router.register('questions', QuizQuestionViewSet)
router.register('evaluations', EvaluationViewSet)

urlpatterns = router.urls