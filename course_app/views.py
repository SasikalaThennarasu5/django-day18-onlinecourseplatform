from django.shortcuts import render, get_object_or_404
from rest_framework import generics
from .models import Instructor, Course, Module, Lesson
from .serializers import InstructorSerializer, CourseSerializer, ModuleSerializer, LessonSerializer

# Use select_related on Lesson to fetch module and course efficiently
class LessonListAPI(generics.ListCreateAPIView):
    queryset = Lesson.objects.select_related('module__course').all().order_by('position')
    serializer_class = LessonSerializer

class LessonDetailAPI(generics.RetrieveAPIView):
    queryset = Lesson.objects.select_related('module__course').all()
    serializer_class = LessonSerializer

class ModuleListAPI(generics.ListCreateAPIView):
    queryset = Module.objects.prefetch_related('lessons').all().order_by('position')
    serializer_class = ModuleSerializer

class CourseListAPI(generics.ListCreateAPIView):
    queryset = Course.objects.prefetch_related('modules').all()
    serializer_class = CourseSerializer

# Simple UI
def home(request):
    courses = Course.objects.prefetch_related('modules').all()
    return render(request, 'course_app/home.html', {'courses': courses})

def course_detail(request, pk):
    course = get_object_or_404(Course.objects.prefetch_related('modules__lessons'), pk=pk)
    return render(request, 'course_app/course_detail.html', {'course': course})
