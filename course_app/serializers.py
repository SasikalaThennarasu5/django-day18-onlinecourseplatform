from rest_framework import serializers
from .models import Instructor, Course, Module, Lesson
class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id','title','position','content']

class ModuleSerializer(serializers.HyperlinkedModelSerializer):
    lessons = serializers.HyperlinkedRelatedField(
        many=True,
        read_only=True,
        view_name='api_lesson_detail'
    )
    class Meta:
        model = Module
        fields = ['url','id','title','position','lessons']

class CourseSerializer(serializers.ModelSerializer):
    modules = ModuleSerializer(many=True, read_only=True)
    instructors = serializers.StringRelatedField(many=True)
    class Meta:
        model = Course
        fields = ['id','title','description','instructors','modules']

class InstructorSerializer(serializers.ModelSerializer):
    courses = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='api_course_detail')
    class Meta:
        model = Instructor
        fields = ['id','name','bio','courses']
