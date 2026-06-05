from rest_framework.routers import DefaultRouter

from .views import (
    FeeStructureViewSet,
    StudentFeeViewSet,
    PaymentViewSet,
    EMIViewSet,
    ScholarshipViewSet
)

router = DefaultRouter()

router.register(
    'fee-structure',
    FeeStructureViewSet
)

router.register(
    'student-fees',
    StudentFeeViewSet
)

router.register(
    'payments',
    PaymentViewSet
)

router.register(
    'emi',
    EMIViewSet
)

router.register(
    'scholarships',
    ScholarshipViewSet
)

urlpatterns = router.urls