from django.contrib import admin
from .models import Instructor, Course, Module, Lesson
admin.site.register(Instructor)
admin.site.register(Course)
admin.site.register(Module)
admin.site.register(Lesson)
