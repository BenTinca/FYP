from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):#new database table
    user = models.OneToOneField(User, on_delete=models.CASCADE)#assigns the post to the user, if user is deleted the post is too
    phone = models.CharField(max_length=20, blank=True)
    account_type = models.CharField(max_length=20)

    #job seeker
    qualification = models.CharField(max_length=255, blank=True, null=True)
    institution = models.CharField(max_length=255, blank=True)
    experience = models.TextField(blank=True)
    Sskills = models.TextField(blank=True)
    Hskills = models.TextField(blank=True)
    profile_photo = models.ImageField(upload_to="profiles/", blank=True)

    # Course Provider
    organisation = models.CharField(max_length=200, blank=True, null=True)
    location = models.CharField(max_length=200, blank=True, null=True)

    #Employer
    company_name = models.CharField(max_length=200, blank=True, null=True)
    industry = models.CharField(max_length=200, blank=True, null=True)
    company_location = models.CharField(max_length=200, blank=True, null=True)


class CoursePost(models.Model): #new database table
    user = models.ForeignKey(User, on_delete=models.CASCADE)#assigns the post to the user, if user is deleted the post is too
    title = models.CharField(max_length=200) #course fields
    post_institution = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    duration = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    deadline = models.DateField()
    description = models.TextField()
    mode = models.CharField(max_length=100)
    grades = models.CharField(max_length=100) 
    GSskills =  models.CharField(max_length=200)
    GHskills = models.CharField(max_length=255, blank=True, default="")
    cost = models.CharField(max_length=50)#course fields
    

    #adds post newest on top
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta: 
        ordering = ['-created_at', '-id']

    def __str__(self): 
        return self.title


class JobPost(models.Model):#new database table
    user = models.ForeignKey(User, on_delete=models.CASCADE)#assigns the post to the user, if user is deleted the post is too
    job_title = models.CharField(max_length=200)#course fields
    company_name = models.CharField(max_length=200)
    job_type = models.CharField(max_length=50)
    job_location = models.CharField(max_length=200)
    job_deadline = models.DateField()
    job_salary = models.CharField(max_length=50)
    job_description = models.TextField()
    work_mode = models.CharField(max_length=100)
    job_education = models.CharField(max_length=200)
    job_experience = models.CharField(max_length=200)
    job_Sskills = models.CharField(max_length=255, blank=True, default="")#course fieldsq
    job_Hskills = models.CharField(max_length=200)
    

    #adds post newest on top
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta: 
        ordering = ['-created_at', '-id']

    def __str__(self): 
        return self.job_title
