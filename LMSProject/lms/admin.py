from django.contrib import admin
from .models import Profile
# for viewing the profile model on the admin page, we need to register the Profile model like following line
admin.site.register(Profile)
