from django.contrib import admin
from .models import School, Classroom, Teacher, Student


@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'abbreviation', 'address']
    search_fields = ['name', 'abbreviation']


@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ['id', 'school', 'year', 'room']
    list_filter = ['school', 'year']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'gender', 'school']
    list_filter = ['school', 'gender']
    filter_horizontal = ['classrooms']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'gender', 'school', 'classroom']
    list_filter = ['school', 'classroom', 'gender']
