from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend

from apis.models import Student
from apis.serializers import StudentSerializer, StudentDetailSerializer
from apis.filters import StudentFilter


class StudentListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/v1/students/          — รายการนักเรียน (filter: school, classroom, first_name, last_name, gender)
    POST /api/v1/students/          — สร้างนักเรียน
    """

    queryset = Student.objects.select_related('school', 'classroom').all()
    serializer_class = StudentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = StudentFilter


class StudentRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/v1/students/<id>/    — รายละเอียดนักเรียน (พร้อมข้อมูลห้องเรียน)
    PUT    /api/v1/students/<id>/    — แก้ไขนักเรียน (ทั้งหมด)
    PATCH  /api/v1/students/<id>/    — แก้ไขนักเรียน (บางส่วน)
    DELETE /api/v1/students/<id>/    — ลบนักเรียน
    """

    queryset = Student.objects.select_related('school', 'classroom__school')

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return StudentDetailSerializer
        return StudentSerializer
