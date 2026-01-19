# -------- This file will contain view functions for the main_app application --------

from django.shortcuts import render, redirect
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView, DetailView
from .models import JobModel, MySkills # import the JobModel and MySkills to interact with job listings and skills in the database
from .forms import JobRequirementsForm # import the JobRequirementsForm to handle job requirements forms
from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse # Importing HttpResponse to send simple HTTP responses




# Create your views here.

def signup(request):
    error_message = ''
    if request.method == 'POST':
        # This is how to create a 'user' form object
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('all-jobs')
        else:
            error_message = 'Invalid sign up - try again'
    # A GET or bad POST request
    form = UserCreationForm()
    context = {'form': form, 'error_message': error_message}
    return render(request, 'registration/signup.html', context)
# def home(request): # define the home view function
#     # Render a template so the base.html layout is used
#     return render(request, 'home.html')

class Home(LoginView): # define the Home class-based view inheriting from LoginView
    template_name = 'home.html' # specify the template to use for rendering the home page

def about(request): # define the about view function
    # send simple HTML response
    return render(request, 'about.html')
# render() similar to res.render() but for Django.

@login_required
def all_jobs_index(request): # define the all_jobs_index view function
    jobs = JobModel.objects.filter(user=request.user) # query the database to get all JobModel entries for the logged-in user.
    return render(request, 'jobs/index.html', {'jobs': jobs})
# render() similar to res.render() but for Django. data is passed as a dictionary.
# this dictionary is passed as 3rd argumetn to render() function and allows the template to access the jobs data.

@login_required
def job_detail(request, job_id): # define the job_detail view function
    job = JobModel.objects.get(id=job_id) # query the database to get a specific JobModel entry by its id.
    
    # OPTION 3: Calculate matching skills (skills that match job requirements) in the view
    # This is more efficient and follows Django best practices
    matching_skills = []
    for skill in job.my_matching_skills.all():
        # Loop through all job requirements
        for requirement in job.requirements.all():
            # Compare skill_name with required_skill_name (case-insensitive)
            if skill.skill_name.lower() == requirement.required_skill_name.lower():
                # Create a dictionary with both skill and its matching requirement
                matching_skills.append({
                    'skill': skill,  # Your skill object
                    'requirement': requirement  # The matching job requirement
                })
                break  # Stop searching once a match is found for this skill
    
    # Get skills not associated with the job (for adding new skills)
    myskills_job_doesnt_have = MySkills.objects.exclude(id__in = job.my_matching_skills.all().values_list('id'))
    
    # Get all skills (for reference)
    myskills = MySkills.objects.all()
    
    # Instantiate JobRequirementsForm to handle job requirements form submissions if needed
    requirements_form = JobRequirementsForm()
    
    # Pass matching_skills to the template along with other context data
    return render(request, 'jobs/detail.html', {
        'job': job,
        'matching_skills': matching_skills,  # NEW: Pre-calculated matches
        'requirements_form': requirements_form,
        'myskills': myskills,
        'myskills_job_doesnt_have': myskills_job_doesnt_have
    })

class MySkillsCreate(LoginRequiredMixin, CreateView): # define the MySkillsCreate class-based view for creating new skills
    model = MySkills # specify model to use
    fields = '__all__' # include all fields from the MySkills model in the form


class MySkillsDetail(LoginRequiredMixin, DetailView): # define the MySkillsDetail class-based view for displaying skill details
    model = MySkills # specify the model to use
    context_object_name = 'myskill' # specify the context object name to use in the template


class MySkillsList(LoginRequiredMixin, ListView): # define the MySkillsList class-based view for displaying a list of skills
    model = MySkills # specify the model to use
    context_object_name = 'skills' # specify the context object name to use in the template

class MySkillsUpdate(LoginRequiredMixin, UpdateView): # define the MySkillsUpdate class-based view for updating existing skills
    model = MySkills # specify the model to use
    fields = ['skill_name', 'proficiency_level'] # specify the fields to include in the form

class MySkillsDelete(LoginRequiredMixin, DeleteView): # define the MySkillsDelete class-based view for deleting skills
    model = MySkills # specify the model to use
    success_url = '/myskills/' # URL to redirect to after successful deletion

class CreateJob(LoginRequiredMixin, CreateView): # define the CreateJob class-based view for creating new job listings
    model = JobModel # specify the model to use
    fields = ['title', 'company', 'description', 'posted_date', 'apply_link'] # include all fields from the JobModel in the form
    # '__all__' value to specify that the form should contain all of the JobModel’s attributes. Alternatively, we could have listed the fields in a list like this: fields = ['title', 'company', 'description', 'posted_date', 'apply_link']
    # success_url = '/all-jobs/' # URL to redirect to after successful form submission
    # this approach always redirects users to the general /all-jobs/ page after a job is created. Instead, it is often more useful to redirect to the specific page of the job that was just created.
    # commented out because CreateView automatically calls get_absolute-url() on the model instance if success_url is not explicitly defined. (models.py updated with get_absolute_url() method)
    def form_valid(self, form): # override the form_valid method to associate the new job with the logged-in user
        form.instance.user = self.request.user # set the user field of the JobModel instance to the currently logged-in user
        return super().form_valid(form) # call the parent class's form_valid method to handle the rest of the form processing

class UpdateJob(LoginRequiredMixin, UpdateView): # define the UpdateJob class-based view for updating existing job listings
    model = JobModel # specify the model to use
    fields = ['title', 'company', 'description', 'posted_date', 'apply_link'] # specify the fields to include in the form

class DeleteJob(LoginRequiredMixin, DeleteView): # define the DeleteJob class-based view for deleting job listings
    model = JobModel # specify the model to use
    success_url = '/all-jobs/' # URL to redirect to after successful deletion

@login_required
def add_job_requirement(request, job_id): # define the add_job_requirement view function to handle adding job requirements
    form = JobRequirementsForm(request.POST) # create an instance of JobRequirementsForm with the submitted data
    if form.is_valid(): # validate the form data
        # this method checks if the submitted form data is valid according to the forms specifications, such as required fields being filled and data types matching the model's requirements.
        new_requirement = form.save(commit=False) # create a new JobRequirements instance without saving to the database yet
        new_requirement.job_id = job_id # associate the new requirement with the specified job using job_id
        new_requirement.save() # save the new requirement to the database
    else:
        print("Form is not valid:", form.errors) # print form errors to the console for debugging if the form is not valid
    return redirect('job-detail', job_id=job_id) # redirect to the job detail page after adding the requirement

@login_required
def associate_skill(request, job_id, skill_id): # define the associate_skill view function to associate a skill with a job
    JobModel.objects.get(id=job_id).my_matching_skills.add(skill_id) # retrieve the JobModel instance by job_id and add the specified skill_id to its my_matching_skills ManyToManyField
    return redirect('job-detail', job_id=job_id) # redirect to the job detail page after associating the skill

@login_required
def skill_match_list(request, job_id):
    # Get the specific job
    job = JobModel.objects.get(id=job_id)
    # Get all names to the skills requires for this job
    # .values_list('required_skill_name', flat=True) gets a flat list of required skill names from the job's requirements.
    required_skill_names = job.requirements.values_list('required_skill_name', flat=True)

    # Find all MySkills instances where skill_name matches any of the required skill names (case-insensitive)
    potential_matches = MySkills.objects.filter(skill_name__in=required_skill_names)
    
    return render(request, 'jobs/match_results.html', {
        'job': job,
        'matches': potential_matches
        })


# add remove_skill view function if needed in the future
# Create a new view function remove_skill(request, job_id, skill_id)
# This function should:
# Retrieve the JobModel instance by job_id
# Remove the skill_id from the job's my_matching_skills ManyToManyField using .remove(skill_id)
# Redirect back to the 'job-detail' page with the same job_id
@login_required
def remove_skill(request, job_id, skill_id):
    JobModel.objects.get(id=job_id).my_matching_skills.remove(skill_id) # retrieve the JobModel instance by job_id and remove the specified skill_id from its my_matching_skills ManyToManyField
    return redirect('job-detail', job_id=job_id) # redirect to the job detail page after removing the skill