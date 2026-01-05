from lms.models import Course, Enrollment, topic, quiz
from django.contrib.auth.models import User
from django.conf import settings
from django.core.files import File
from django.db import connection
from pprint import pprint
import random

def run():
    obj = topic.objects.filter(id = 8)[0]
    obj.topicNum = 8
    obj.save()