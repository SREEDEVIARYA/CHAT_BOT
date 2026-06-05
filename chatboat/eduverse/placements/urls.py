from rest_framework.routers import DefaultRouter

from .views import (
    CompanyViewSet,
    PlacementProfileViewSet,
    JobPostingViewSet,
    JobApplicationViewSet,
    InterviewViewSet,
    PlacementOfferViewSet
)

router = DefaultRouter()

router.register('companies', CompanyViewSet)
router.register('profiles', PlacementProfileViewSet)
router.register('jobs', JobPostingViewSet)
router.register('applications', JobApplicationViewSet)
router.register('interviews', InterviewViewSet)
router.register('offers', PlacementOfferViewSet)

urlpatterns = router.urls