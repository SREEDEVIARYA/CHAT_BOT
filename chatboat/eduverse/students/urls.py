from rest_framework.routers import DefaultRouter

from .views import *

router = DefaultRouter()

router.register('students', StudentViewSet)
router.register('courses', CourseViewSet)
router.register('enrollments', EnrollmentViewSet)
router.register('attendance', AttendanceViewSet)
router.register('assignments', AssignmentViewSet)
router.register('submissions', AssignmentSubmissionViewSet)
router.register('quizzes', QuizViewSet)
router.register('results', QuizResultViewSet)
router.register('certificates', CertificateViewSet)

urlpatterns = router.urls