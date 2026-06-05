from rest_framework import viewsets

from .models import (
    Company,
    PlacementProfile,
    JobPosting,
    JobApplication,
    Interview,
    PlacementOffer
)

from .serializers import (
    CompanySerializer,
    PlacementProfileSerializer,
    JobPostingSerializer,
    JobApplicationSerializer,
    InterviewSerializer,
    PlacementOfferSerializer
)


class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer


class PlacementProfileViewSet(viewsets.ModelViewSet):
    queryset = PlacementProfile.objects.all()
    serializer_class = PlacementProfileSerializer


class JobPostingViewSet(viewsets.ModelViewSet):
    queryset = JobPosting.objects.all()
    serializer_class = JobPostingSerializer


class JobApplicationViewSet(viewsets.ModelViewSet):
    queryset = JobApplication.objects.all()
    serializer_class = JobApplicationSerializer


class InterviewViewSet(viewsets.ModelViewSet):
    queryset = Interview.objects.all()
    serializer_class = InterviewSerializer


class PlacementOfferViewSet(viewsets.ModelViewSet):
    queryset = PlacementOffer.objects.all()
    serializer_class = PlacementOfferSerializer