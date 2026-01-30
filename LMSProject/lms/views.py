from django.views.generic.base import TemplateView
from django.views.generic import DetailView, ListView
from django.shortcuts import render, redirect
from lms.models import Course, Enrollment, topic, quiz, Post
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import (
    UserRegisterForm,
    UserUpdateForm,
    ProfileUpdateForm
)
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse
# Create your views here.
class HomeView(TemplateView):
    template_name = 'lms/home.html'
    # template engines like jinja can be used by another method

def PostListView(request, course_id):
    posts = Post.objects.all()
    course = Course.objects.filter(id = course_id)
    context = {
        'posts':posts,
        'course':course
    }
    return render(request, 'lms/discussion.html', context)

def CourseListView(request):
    courses=Course.objects.all()
    currUser=request.user
    # course_set is a method not a function, to get the query set, use .all()
    if currUser.is_authenticated:
        enrollments = Enrollment.objects.filter(user=currUser)
        dictionary = enrollments.values('percentCompleted', 'course__id')
        enrolledCourses = currUser.course_set.all()
    else:
        enrollments = []
        dictionary = []
        enrolledCourses = []
    context = {
        'courses': courses,
        'dictionary':dictionary,
        'enrolledCourses': enrolledCourses
    }
    return render(request, 'lms/courses.html', context)

@login_required
def enroll_course(request, pk):
    course = get_object_or_404(Course, id = pk)

    Enrollment.objects.get_or_create(
        course = course,
        user = request.user
    )

    return redirect('lms-course-detail', pk = course.id)


def profileMyCoursesView(request):
    currUser=request.user
    enrollments = Enrollment.objects.filter(user = currUser)
    context = {
        'enrollments':enrollments
    }
    return render(request, 'lms/profile_myCourses.html', context)

def CourseDetailView(request, course_id):
    course = get_object_or_404(Course, pk = course_id)
    first_lesson = course.topic_set.first()
    if first_lesson:
        return redirect('lms-course-topic',course_id = course.id, topic_id=first_lesson.id)
    return render(request, 'lms/course_detail.html')

def yt_embed_url(url) ->str:
    if "youtube.com/watch?v=" in url:
        trailing_part = url.split('v=')[-1]
        ans = trailing_part.split('&')[0]
        return f"https://www.youtube.com/embed/{ans}"
    
    # <iframe width="1521" height="561" src="https://www.youtube.com/embed/J7gPUP0aRug" title="4-bit Adder and Subtractor Circuit Explained" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    elif "youtu.be/" in url:
        ans = url.split('/')[-1]
        return f"https://www.youtube.com/embed/{ans}"
    # if it's already an embed link(youtube.com/watch?v= not present or url not shortened) it returns url
    return url
# <iframe width="1521" height="561" src="https://www.youtube.com/embed/a7dfSBrTZtE" title="For, While and do-while loops in C++ | C++ Tutorials for Beginners #10" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
def lesson_detail(request, course_id, topic_id):
    course = Course.objects.get(pk = course_id)
    topics = course.topic_set.all()
    quizes = course.quiz_set.all()
    currLesson = get_object_or_404(
        topic,
        pk = topic_id,
        course_id = course_id
    )
    embed_url = yt_embed_url(currLesson.video)
    context = {
        'lesson':currLesson,
        'course':course,
        'topics':topics,
        'quizzes':quizes,
        'embed_video': embed_url
    }
    return render(request, 'lms/course_detail.html', context)

def registerView(request):
    # if we get a POST request we will try to validate our data(instantiate a form with that POST data) and if it's a get request then we will simply render a blank form (instantiate a blank form and render that)
    if request.method=='POST':
        form = UserRegisterForm(request.POST)
        # now whatever form we get is stored in the form variable(that can be anything wrong/invalid data also)
        if form.is_valid(): # check for is form valid on submit
            user = form.save()
            group = form.cleaned_data['group']
            group.user_set.add(user)
            # since we come inside this "if" only when data entered is valid, then we want to return a success flash message by messages.success(request, f'Account created for {username}!')
            # we also need to update our template to show any flash messages
            messages.success(request, 'Your account has been created! You can now log in with your credentials')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'lms/register.html', {'form': form})
    # what happens when a wrong username(username already uses) is submitted for registration?
    # since we have submitted data, request method is POST, it falls in the if request.method=='POST': if condition, then form variable stores a UserCreation form with the request.POST data (the data we entered when we submitted(made post request))... Then, the check for if form.is_valid(): becomes False, and we fall out of the parent if(if request.method=='POST':) and we return a render request with a form that has the form variable's data 
    # render(request, 'lms/register.html', {'form': form})
    # When the url is opened by typing a link of "/register", the request method is POST, so the if condition if request.method=='POST': is false and we fall to the else statement and render an empty form... then we return the empty form(stored in the form varible and returned by passing it as a context dictionary in the render line {'form': form})

@login_required
def profileView(request):
    # Django uses the lowercase model name for reverse ORM relations by default. In the Profile model, there is a forward relation from Profile to User (profile.user). Django automatically creates a reverse relation from User to Profile, accessible as user.profile, not user.Profile. request.user is unrelated to ORM reverse relations and is provided by Django’s authentication middleware.
    u_form = UserUpdateForm(instance=request.user)
    p_form = ProfileUpdateForm(instance=request.user.profile)
    # 'u_form' variable will be accessible in the template


    if request.method=='POST':
        u_form=UserUpdateForm(request.POST, instance=request.user)
        p_form=ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid and p_form.is_valid:
            u_form.save()
            p_form.save()
            messages.success(request, 'Profile Updated Successfully')
            # you dave to redirect for post get redirect pattern
            return redirect('profile')
    context={
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'lms/profile_my.html', context)