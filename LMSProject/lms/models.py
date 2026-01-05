from django.db import models
from django.contrib.auth.models import User
from PIL import Image
from django.db.models.functions import Lower


# since we created a profile, so the profile has a one-to-one relation with the user, so we can actually access the profile associated with the user directly using the user
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default = 'default.avif', upload_to = 'profile_pics/')
    def __str__(self):
        return f'{self.user.username} Profile'
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        img = Image.open(self.image.path)
        if img.height > 300 or img.width >300:
            output_size=(300,300)
            img.thumbnail(output_size)
            img.save(self.image.path)

class Course(models.Model):
    name = models.TextField()
    CourseIcon = models.ImageField(default = 'default_course_fav.jpg', upload_to = 'course_favs/')
    about = models.TextField()
    users = models.ManyToManyField(User, through = 'Enrollment')
    
    # default ordering made:::
    class Meta:
        ordering = [Lower('name')]
    
    def __str__(self):
        return self.name
    
    def save(self):
        super().save()
        img = Image.open(self.CourseIcon.path)
        if(img.height>300 or img.width>300):
            output_size = (300,300)
            img.thumbnail(output_size)
            img.save(self.CourseIcon.path)

class Post(models.Model):
    body = models.TextField(default = '')
    time_posted = models.DateTimeField()
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

class Enrollment(models.Model):
    percentCompleted = models.SmallIntegerField(default = 0)
    feedBack = models.TextField(default = '')
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    course = models.ForeignKey(Course, on_delete = models.CASCADE)


class topic(models.Model):
    topicName = models.TextField()
    about = models.TextField()
    topicNum = models.IntegerField()
    video = models.URLField(default = '')
    course = models.ForeignKey(Course, on_delete = models.CASCADE)
    def __str__(self):
        return self.topicName
    
    class Meta:
        ordering = ['topicNum']


class quiz(models.Model):
    title = models.TextField()
    course = models.ForeignKey(Course, on_delete = models.CASCADE)

    def __str__(self):
        return self.title
    class Meta:
        ordering = [Lower('title')]


class quizQuestions(models.Model):
    class TypeChoices(models.TextChoices):
        A = '1'
        B = '2'
        C = '3'
        D = '4'
    problem = models.TextField()
    qNo = models.SmallIntegerField()
    answer = models.CharField(max_length=1, choices=TypeChoices.choices)
    # options ke liye can use TextChoices class, answers setting and validation
    parentQuiz = models.ForeignKey(quiz, on_delete = models.CASCADE)

    def __str__(self):
        return self.qNo
