from django import forms
from .models import JobRequirements


class JobRequirementsForm(forms.ModelForm): # create a form for JobRequirements model
    class Meta: # Meta class to specify model and fields to include in the form
        model = JobRequirements # specify the model to use
        fields = ['required_skill_name', 'experience_level'] # specify the fields to include in the form
        # add widgets or custom validation if needed 
        # Meta class is a way to provide metadata to the form, such as which model it is associated with and which fields should be included in the form.
        # Many of the attributes in the Meta class are in common with CBV (class based views) like CreateView and UpdateView because the CBV was using them behind the scenes to create a ModelForm.