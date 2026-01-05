from django import forms
from django.contrib.auth.models import User, Group
from django.contrib.auth.forms import UserCreationForm
from .models import Profile, Course
from django.utils import timezone
from django.shortcuts import redirect, render

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()
    group = forms.ModelChoiceField(queryset = Group.objects.all(), label="Role",required = True)
    class Meta:
        model = User
        # fields = ['FirstName', 'LastName', 'role', 'username', 'email', 'password1', 'password2']
        fields = ['first_name', 'last_name', 'group', 'username', 'email', 'password1', 'password2']


def index(response, id):
    course = Course.objects.get(id=id)
    if response.method=='POST':
        if response.POST.get("postButton"):
            txt=response.POST.get("postText")
            if len(txt)>2:
                course.post_set.create(
                    body=txt,
                    time_posted=timezone.now(),
                    course = course,
                    sender = response.user,
                )
            return redirect('lms/discussion.html',id=id)
        posts = course.post_set.all()
        return render(
            response,
        'lms/discussion.html', {
        'course': course,
        'posts': posts,
    })


class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email']
        # we can't have our profile picture here yet, that'll be present in the Profile model not the User model, so for updating Profile picture, we need another form

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model=Profile
        fields = ['image']
        # whenever we put these 2 forms on the template, it'll look like a single form