from rest_framework.routers import DefaultRouter

from .views import (
    DepartmentViewSet,
    EmployeeViewSet,
    AttendanceViewSet,
    LeaveRequestViewSet,
    PayrollViewSet,
    PerformanceReviewViewSet,
    EmployeeDocumentViewSet
)

router = DefaultRouter()

router.register('departments', DepartmentViewSet)
router.register('employees', EmployeeViewSet)
router.register('attendance', AttendanceViewSet)
router.register('leave', LeaveRequestViewSet)
router.register('payroll', PayrollViewSet)
router.register('performance', PerformanceReviewViewSet)
router.register('documents', EmployeeDocumentViewSet)

urlpatterns = router.urls