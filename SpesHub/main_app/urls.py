# -------- This file will define URL patterns for the main_app application --------

from django.urls import path, include
from . import views # importing views to connect routes to view functions

urlpatterns = [
    # Define your URL patterns here
    path('', views.Home.as_view(), name='home'), # the code defines a root URL that maps to the home view
    path('accounts/signup/', views.signup, name='signup'),  # URL pattern for user signup
    path('accounts/login/', views.LoginView.as_view(), name='login'),  # URL pattern for user login
    path('accounts/', include(('django.contrib.auth.urls', 'auth'))),  # Include default auth URLs with namespace
    path('about/', views.about, name='about'),
    path('all-jobs/', views.all_jobs_index, name='all-jobs'), # URL pattern for all jobs view
    path('jobs/<int:job_id>/', views.job_detail, name='job-detail'), # URL pattern for job detail view
    path('jobs/create/', views.CreateJob.as_view(), name='create-job'), # URL pattern for creating a new job
    path('jobs/<int:pk>/update/', views.UpdateJob.as_view(), name='update-job'), # URL pattern for updating an existing job
    path('jobs/<int:pk>/delete/', views.DeleteJob.as_view(), name='delete-job'), # URL pattern for deleting a job
    path('jobs/<int:job_id>/add-requirement/', views.add_job_requirement, name='add-job-requirement'), # URL pattern for adding job requirement
    path('myskills/create/', views.MySkillsCreate.as_view(), name='myskills-create'), # URL pattern for creating a new skill
    path('myskills/<int:pk>/', views.MySkillsDetail.as_view(), name='myskills-detail'), # URL pattern for my skills detail view
    path('myskills/', views.MySkillsList.as_view(), name='myskills-list'), # URL pattern for my skills list view
    path('myskills/<int:pk>/update/', views.MySkillsUpdate.as_view(), name='myskills-update'), # URL pattern for updating a skill
    path('myskills/<int:pk>/delete/', views.MySkillsDelete.as_view(), name='myskills-delete'), # URL pattern for deleting a skill
    path('jobs/<int:job_id>/associate-skill/<int:skill_id>/', views.associate_skill, name='associate-skill'), # URL pattern for associating a skill with a job
    path('jobs/<int:job_id>/matches/', views.skill_match_list, name='skill-match-list'), # URL pattern for skill match list view
    path('jobs/<int:job_id>/remove-skill/<int:skill_id>/', views.remove_skill, name='remove-skill'), # URL pattern for removing a skill from a job  

]