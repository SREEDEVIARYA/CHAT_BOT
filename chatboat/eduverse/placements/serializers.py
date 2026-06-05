from rest_framework import serializers

from .models import (
    Company,
    PlacementProfile,
    JobPosting,
    JobApplication,
    Interview,
    PlacementOffer
)


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = '__all__'


class PlacementProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlacementProfile
        fields = '__all__'


class JobPostingSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobPosting
        fields = '__all__'


class JobApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobApplication
        fields = '__all__'


class InterviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Interview
        fields = '__all__'


class PlacementOfferSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlacementOffer
        fields = '__all__'