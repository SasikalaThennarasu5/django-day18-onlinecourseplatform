from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('courses/<int:pk>/', views.course_detail, name='course_detail'),
    path('api/lessons/', views.LessonListAPI.as_view(), name='api_lessons'),
    path('api/lessons/<int:pk>/', views.LessonDetailAPI.as_view(), name='api_lesson_detail'),
    path('api/modules/', views.ModuleListAPI.as_view(), name='api_modules'),
    path('api/courses/', views.CourseListAPI.as_view(), name='api_course_detail'),
]
