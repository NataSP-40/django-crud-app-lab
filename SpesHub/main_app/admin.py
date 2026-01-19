from django.contrib import admin
from .models import MySkills

# Register your models here.
# to manage JobModel data via admin interface, we need to register it here.
from .models import JobModel, JobRequirements # import the JobModel and JobRequirements

admin.site.register(JobModel) # register the JobModel with the admin site so we can manage job listings through the Django admin interface.
admin.site.register(JobRequirements) # register the JobRequirements model with the admin site to manage job requirements through the Django admin interface.

admin.site.register(MySkills) # register the MySkills model with the admin site to manage skills through the Django admin interface.