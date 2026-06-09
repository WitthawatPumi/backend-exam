from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend

from apis.models import Classroom
from apis.serializers import ClassroomSerializer, ClassroomDetailSerializer
from apis.filters import ClassroomFilter


class ClassroomListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/v1/classrooms/        — รายการห้องเรียน (filter: school)
    POST /api/v1/classrooms/        — สร้างห้องเรียน
    """

    queryset = Classroom.objects.select_related('school').all()
    serializer_class = ClassroomSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = ClassroomFilter


class ClassroomRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/v1/classrooms/<id>/  — รายละเอียดห้องเรียน (พร้อมรายชื่อครูและนักเรียน)
    PUT    /api/v1/classrooms/<id>/  — แก้ไขห้องเรียน (ทั้งหมด)
    PATCH  /api/v1/classrooms/<id>/  — แก้ไขห้องเรียน (บางส่วน)
    DELETE /api/v1/classrooms/<id>/  — ลบห้องเรียน
    """

    queryset = Classroom.objects.select_related('school').prefetch_related(
        'teachers', 'students'
    )

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return ClassroomDetailSerializer
        return ClassroomSerializer
