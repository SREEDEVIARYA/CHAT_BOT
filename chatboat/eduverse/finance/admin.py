from django.contrib import admin

from .models import (
    FeeStructure,
    StudentFee,
    Payment,
    EMI,
    Scholarship
)

admin.site.register(FeeStructure)
admin.site.register(StudentFee)
admin.site.register(Payment)
admin.site.register(EMI)
admin.site.register(Scholarship)