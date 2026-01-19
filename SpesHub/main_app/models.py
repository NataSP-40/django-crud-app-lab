from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


# D Model = Py class that defined how db table should look and behave.
# Each model maps to a single db table.
# Fields = columns in the db table.
# Each field is represented by an instance of a Field class, e.g., CharField, DateField, URLField, etc.


# define a tuple of experience level choices
EXPERIENCE_LEVEL_CHOICES = (
    ('Entry', 'Entry Level'),
    ('Mid', 'Mid Level'),
    ('Senior', 'Senior Level'),
)

# Create your models here.


class MySkills(models.Model):
    skill_name = models.CharField(max_length=100) # this field stores the name of the skill
    proficiency_level = models.CharField(max_length=50, choices=EXPERIENCE_LEVEL_CHOICES)

    def __str__(self):
        return f'{self.skill_name}' # String representation of the MySkills model. self.skill_name is returned when the MySkills instance is printed or displayed.
        
    def get_absolute_url(self):
        return reverse('myskills-detail', kwargs={'pk': self.id})
        # get_absolute_url method generates the URL for the my-skills detail view based on the instance's id.
        # get_absolute_url method is common Django reverse function to generate URLs for model instances.
        # It allows easy linking to the detail page of a specific skill identified by its primary key (pk).

class JobModel(models.Model):
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    description = models.TextField(max_length=300)
    posted_date = models.DateField()
    apply_link = models.URLField(blank=True)
    # Additional fields can be added as needed to practice migrations and database interactions.
    # salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    # location = models.CharField(max_length=100, null=True, blank=True)
    my_matching_skills = models.ManyToManyField(MySkills) # Many-to-Many relationship with MySkills model
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    # ForeignKey relationship with User model to associate each job listing with a specific user.

    # String representation of the model for easier identification
    # best practice to override __str__ method in Django models is to provide a human-readable representation of the model instances. in this case, it returns the job title and company name.
    def __str__(self):
        return f"{self.title} at {self.company}"
    
    # definig a method to get URL for the job detail page
    def get_absolute_url(self):
        #use the reverse function to generate the URL for the job detail view based on the job's id.
        return reverse('job-detail', kwargs={'job_id': self.id})
    # the reverse method will return the correct path for the job detail view, allowing us to easily link to the detail page of a specific job listing.


class JobRequirements(models.Model):
    required_skill_name = models.CharField(max_length=100) # this field stores the name of the required skill
    experience_level = models.CharField(max_length=50, choices=EXPERIENCE_LEVEL_CHOICES)

    # create a job_requirements model to store job requirements
    job = models.ForeignKey(JobModel, on_delete=models.CASCADE, related_name='requirements')
    # the ForeignKey field establishes a many-to-one relationship between JobRequirements and JobModel.
    # related_name='requirements' allows accessing all requirements for a specific job using job.requirements.all()

    def __str__(self):
        return f"{self.required_skill_name} - {self.experience_level}" # String representation of the JobRequirements model
    
    class Meta:
        # define the ordering of JobRequirements instances when queried from the database.
        ordering = ['required_skill_name']
        # this will ensure that when we retrieve JobRequirements from the database, they will be ordered alphabetically by required_skill_name.
