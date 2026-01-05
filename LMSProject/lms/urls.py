from django.urls import path
from django.views.generic import TemplateView
from . import views
from .views import (
HomeView, 
CourseListView, 
registerView, 
profileView,
profileMyCoursesView
)

urlpatterns = [
    path('', HomeView.as_view(), name = 'lms-home'),
    path('courses/<int:course_id>/', views.CourseDetailView, name = 'lms-course-detail'),
    path('courses/<int:course_id>/discussion', views.PostListView, name = 'lms-course-posts'),
    path('courses/<int:course_id>/lesson/<int:topic_id>/', views.lesson_detail, name = 'lms-course-topic'),
    path('courses/enroll/<int:pk>', views.enroll_course, name='lms-course-enroll'),
    path('courses/', CourseListView, name = 'lms-courses'),
    path('register/', registerView, name='lms-register'),
    path('profile/', profileView, name='profile'),
    path('profile/myCourses', profileMyCoursesView, name='lms-my-courses')
]
