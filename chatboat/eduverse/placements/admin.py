from django.contrib import admin

from .models import (
    Company,
    PlacementProfile,
    JobPosting,
    JobApplication,
    Interview,
    PlacementOffer
)

admin.site.register(Company)
admin.site.register(PlacementProfile)
admin.site.register(JobPosting)
admin.site.register(JobApplication)
admin.site.register(Interview)
admin.site.register(PlacementOffer)