import django_filters
from .models import School, Classroom, Teacher, Student


class SchoolFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains', label='ชื่อโรงเรียน (contains)')

    class Meta:
        model = School
        fields = ['name']


class ClassroomFilter(django_filters.FilterSet):
    school = django_filters.NumberFilter(field_name='school__id', label='ID โรงเรียน')

    class Meta:
        model = Classroom
        fields = ['school']


class TeacherFilter(django_filters.FilterSet):
    school = django_filters.NumberFilter(field_name='school__id', label='ID โรงเรียน')
    classroom = django_filters.NumberFilter(
        field_name='classrooms__id',
        label='ID ห้องเรียน',
    )
    first_name = django_filters.CharFilter(lookup_expr='icontains', label='ชื่อ (contains)')
    last_name = django_filters.CharFilter(lookup_expr='icontains', label='นามสกุล (contains)')
    gender = django_filters.ChoiceFilter(
        choices=[('M', 'ชาย'), ('F', 'หญิง'), ('O', 'อื่น ๆ')],
        label='เพศ',
    )

    class Meta:
        model = Teacher
        fields = ['school', 'classroom', 'first_name', 'last_name', 'gender']


class StudentFilter(django_filters.FilterSet):
    school = django_filters.NumberFilter(field_name='school__id', label='ID โรงเรียน')
    classroom = django_filters.NumberFilter(field_name='classroom__id', label='ID ห้องเรียน')
    first_name = django_filters.CharFilter(lookup_expr='icontains', label='ชื่อ (contains)')
    last_name = django_filters.CharFilter(lookup_expr='icontains', label='นามสกุล (contains)')
    gender = django_filters.ChoiceFilter(
        choices=[('M', 'ชาย'), ('F', 'หญิง'), ('O', 'อื่น ๆ')],
        label='เพศ',
    )

    class Meta:
        model = Student
        fields = ['school', 'classroom', 'first_name', 'last_name', 'gender']
