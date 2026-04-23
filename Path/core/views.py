from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Profile
from .models import CoursePost
from .models import JobPost
from django.shortcuts import render, get_object_or_404
from itertools import chain
from django.db.models import Q
from .utils import skill_match #importing match algorithm

from .forms import CustomUserCreationForm #form



def home(request):
    return render(request, "core/index.html")

#view
def sign_in(request):
    #log user in
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("base")#redirects the user to the pagecd 
        else:
            return render(
                request,
                "core/sign_in.html", {"error": "Invalid username or password"}
            )

    return render(request, "core/sign_in.html")


def sign_up(request):
    #creates new account
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            login(request, user) #allows user to auto log in after signup
            return redirect("profile")#redirects the user to the page after sign up has been submited 
    else:
        form = CustomUserCreationForm()

    return render(request, "core/sign_up.html", {"form": form})


def sign_out(request):
    logout(request)
    return redirect("sign_in")


@login_required
def base(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    posts = CoursePost.objects.all()  # everyone sees all posts
    jobs = JobPost.objects.all()

    # search bar
    query = request.GET.get("q")

    if query:
        posts = CoursePost.objects.filter(
            Q(title__icontains=query) |
            Q(GSskills__icontains=query) |
            Q(GHskills__icontains=query)
        )

        jobs = JobPost.objects.filter(
            Q(job_title__icontains=query) |
            Q(job_Sskills__icontains=query) |
            Q(job_Hskills__icontains=query)
        )
    else:
        posts = CoursePost.objects.all()
        jobs = JobPost.objects.all()
         # search bar


    combined = list(chain(posts, jobs))

    # Tag each item
    for item in combined:
        if isinstance(item, JobPost):
            item.item_type = "job"
        else:
            item.item_type = "post"

    #post are sortet as newest on top
    combined.sort(key=lambda x: x.created_at, reverse=True)

    return render(request, "core/base.html", {
        "profile": profile,
        "items": combined,
    })





@login_required#job posts page
def create_job_post(request):
    if request.method == "POST":
        JobPost.objects.create(
            user=request.user,
            job_title=request.POST.get("job_title"),
            company_name=request.POST.get("company_name"),
            job_type=request.POST.get("job_type"),
            job_location=request.POST.get("job_location"),
            job_deadline=request.POST.get("job_deadline"),
            job_salary=request.POST.get("job_salary"),
            job_description=request.POST.get("job_description"),
            work_mode=request.POST.get("work_mode"),
            job_education=request.POST.get("job_education"),
            job_experience=request.POST.get("job_experience"),
            job_Sskills=request.POST.get("job_Sskills"),
            job_Hskills=request.POST.get("job_Hskills"),
        )
        return redirect("base")
    return render(request, "core/create_job.html")
    
@login_required#course posts page
def create_course_post(request):
    if request.method == "POST":
        CoursePost.objects.create(
            user=request.user,
            title=request.POST.get("title"),
            post_institution=request.POST.get("post_institution"),
            category=request.POST.get("category"),
            duration=request.POST.get("duration"),
            location=request.POST.get("location"),
            deadline=request.POST.get("deadline"),
            description=request.POST.get("description"),
            mode=request.POST.get("mode"),
            grades=request.POST.get("grades"),
            GSskills=request.POST.get("GSskills"),
            GHskills=request.POST.get("GHskills"),
            cost=request.POST.get("cost"),
        )
        return redirect("base")
    return render(request, "core/create_course.html")


@login_required#link to course post
def post_detail(request, post_id):
    profile, created = Profile.objects.get_or_create(user=request.user)
    post = get_object_or_404(CoursePost, id=post_id)

    return render(request, "core/post_detail.html",{
        "profile": profile,
        "post": post,
    })

@login_required#link to job post
def job_detail(request, job_id):
    job = get_object_or_404(JobPost, id=job_id)
    profile = Profile.objects.get(user=request.user)

    #skill match on job posts
    match_data = None

    if profile.account_type == "job_seeker":
        match_data = skill_match(
            job.job_Sskills, job.job_Hskills,
            profile.Sskills, profile.Hskills
        )

    return render(request, "core/job_detail.html",{
        "job": job,
        "profile": profile,
        "match_data": match_data,
    })




@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)


    if request.method == "POST": #my saving logic
         
        #user fields
        request.user.username = request.POST.get("username")
        request.user.last_name = request.POST.get("last_name")
        request.user.email = request.POST.get("email")
        request.user.save()
        profile.phone = request.POST.get("phone")
        profile.account_type = request.POST.get("account_type")

        #job seeker
        profile.qualification = request.POST.get("qualification")
        profile.institution = request.POST.get("institution")
        profile.experience = request.POST.get("experience")
        profile.Sskills = request.POST.get("Sskills")
        profile.Hskills = request.POST.get("Hskills")

        # Course provider hidden fields
        profile.organisation = request.POST.get("organisation")
        profile.location = request.POST.get("location")


        #Employer 
        profile.company_name = request.POST.get("company_name")
        profile.company_location = request.POST.get("company_location")
        profile.industry = request.POST.get("industry")
        
        if request.FILES.get("profile_photo"):
            profile.profile_photo = request.FILES["profile_photo"]

        profile.save()

        return redirect("profile")  #relods the page after saved
    return render(request, "core/profile.html", {"profile": profile})

