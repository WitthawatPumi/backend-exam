from rest_framework import serializers
from .models import School, Classroom, Teacher, Student


# ─── School Serializers ────────────────────────────────────────────────────────

class SchoolSerializer(serializers.ModelSerializer):
    """ใช้สำหรับ create / update / list"""

    class Meta:
        model = School
        fields = ['id', 'name', 'abbreviation', 'address']


class SchoolDetailSerializer(serializers.ModelSerializer):
    """ใช้สำหรับ detail — แสดงจำนวนห้องเรียน ครู นักเรียน"""

    classroom_count = serializers.SerializerMethodField()
    teacher_count = serializers.SerializerMethodField()
    student_count = serializers.SerializerMethodField()

    class Meta:
        model = School
        fields = [
            'id', 'name', 'abbreviation', 'address',
            'classroom_count', 'teacher_count', 'student_count',
        ]

    def get_classroom_count(self, obj):
        return obj.classrooms.count()

    def get_teacher_count(self, obj):
        return obj.teachers.count()

    def get_student_count(self, obj):
        return obj.students.count()


# ─── Classroom Serializers ─────────────────────────────────────────────────────

class ClassroomSerializer(serializers.ModelSerializer):
    """ใช้สำหรับ create / update / list"""

    school_name = serializers.CharField(source='school.name', read_only=True)

    class Meta:
        model = Classroom
        fields = ['id', 'school', 'school_name', 'year', 'room']


class TeacherBriefSerializer(serializers.ModelSerializer):
    """ข้อมูลครูแบบย่อ — ใช้ใน ClassroomDetailSerializer"""

    class Meta:
        model = Teacher
        fields = ['id', 'first_name', 'last_name', 'gender']


class StudentBriefSerializer(serializers.ModelSerializer):
    """ข้อมูลนักเรียนแบบย่อ — ใช้ใน ClassroomDetailSerializer"""

    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'gender']


class ClassroomDetailSerializer(serializers.ModelSerializer):
    """ใช้สำหรับ detail — แสดงรายชื่อครูและนักเรียน"""

    school_name = serializers.CharField(source='school.name', read_only=True)
    teachers = TeacherBriefSerializer(many=True, read_only=True)
    students = StudentBriefSerializer(many=True, read_only=True)

    class Meta:
        model = Classroom
        fields = ['id', 'school', 'school_name', 'year', 'room', 'teachers', 'students']


# ─── Teacher Serializers ───────────────────────────────────────────────────────

class ClassroomBriefSerializer(serializers.ModelSerializer):
    """ข้อมูลห้องเรียนแบบย่อ — ใช้ใน TeacherDetailSerializer"""

    school_name = serializers.CharField(source='school.name', read_only=True)

    class Meta:
        model = Classroom
        fields = ['id', 'school', 'school_name', 'year', 'room']


class TeacherSerializer(serializers.ModelSerializer):
    """ใช้สำหรับ create / update / list"""

    school_name = serializers.CharField(source='school.name', read_only=True)

    class Meta:
        model = Teacher
        fields = ['id', 'school', 'school_name', 'first_name', 'last_name', 'gender', 'classrooms']


class TeacherDetailSerializer(serializers.ModelSerializer):
    """ใช้สำหรับ detail — แสดงรายชื่อห้องเรียนที่สอน"""

    school_name = serializers.CharField(source='school.name', read_only=True)
    classrooms = ClassroomBriefSerializer(many=True, read_only=True)

    class Meta:
        model = Teacher
        fields = ['id', 'school', 'school_name', 'first_name', 'last_name', 'gender', 'classrooms']


# ─── Student Serializers ───────────────────────────────────────────────────────

class StudentSerializer(serializers.ModelSerializer):
    """ใช้สำหรับ create / update / list"""

    school_name = serializers.CharField(source='school.name', read_only=True)
    classroom_display = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = [
            'id', 'school', 'school_name',
            'classroom', 'classroom_display',
            'first_name', 'last_name', 'gender',
        ]

    def get_classroom_display(self, obj):
        if obj.classroom:
            return f'ปี {obj.classroom.year}/{obj.classroom.room}'
        return None


class StudentDetailSerializer(serializers.ModelSerializer):
    """ใช้สำหรับ detail — แสดงข้อมูลห้องเรียน"""

    school_name = serializers.CharField(source='school.name', read_only=True)
    classroom = ClassroomBriefSerializer(read_only=True)

    class Meta:
        model = Student
        fields = [
            'id', 'school', 'school_name',
            'classroom',
            'first_name', 'last_name', 'gender',
        ]
