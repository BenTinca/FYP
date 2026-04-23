from django.urls import path
from core import views


#routes
urlpatterns = [
    path("", views.home, name="home"),
    path("sign-in/", views.sign_in, name="sign_in"),
    path("sign-up/", views.sign_up, name="sign_up"),
    path("base/", views.base, name="base"),
    path("profile/", views.profile, name="profile"),
    


    path("create-job-post/", views.create_job_post, name="create_job"),
    path("create-course-post/", views.create_course_post, name="create_course"),

    #adds url for individual posts
    path("base/", views.base, name="base"),
    path("post/<int:post_id>/", views.post_detail, name="post_detail"), #post id
    path("job/<int:job_id>/", views.job_detail, name="job_detail"),
]




