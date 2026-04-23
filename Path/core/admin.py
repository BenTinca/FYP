from django.contrib import admin
from .models import Profile
from .models import Profile, CoursePost
from .models import Profile, JobPost



@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "account_type", "qualification")


@admin.register(CoursePost) 
class CoursePostAdmin(admin.ModelAdmin):
    list_display = ("title", "post_institution", "category", "mode", "cost", "created_at")


@admin.register(JobPost)
class JobPostAdmin(admin.ModelAdmin):
    list_display = ("job_title", "company_name", "job_type", "work_mode", "job_salary", "created_at")