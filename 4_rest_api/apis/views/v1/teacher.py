from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend

from apis.models import Teacher
from apis.serializers import TeacherSerializer, TeacherDetailSerializer
from apis.filters import TeacherFilter


class TeacherListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/v1/teachers/          — รายการครู (filter: school, classroom, first_name, last_name, gender)
    POST /api/v1/teachers/          — สร้างครู
    """

    queryset = Teacher.objects.select_related('school').prefetch_related('classrooms').all()
    serializer_class = TeacherSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = TeacherFilter

    def get_queryset(self):
        # distinct เพื่อป้องกัน duplicate จาก M2M join ตอน filter classroom
        return super().get_queryset().distinct()


class TeacherRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/v1/teachers/<id>/    — รายละเอียดครู (พร้อมรายชื่อห้องเรียนที่สอน)
    PUT    /api/v1/teachers/<id>/    — แก้ไขครู (ทั้งหมด)
    PATCH  /api/v1/teachers/<id>/    — แก้ไขครู (บางส่วน)
    DELETE /api/v1/teachers/<id>/    — ลบครู
    """

    queryset = Teacher.objects.select_related('school').prefetch_related(
        'classrooms__school'
    )

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return TeacherDetailSerializer
        return TeacherSerializer
