from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend

from apis.models import School
from apis.serializers import SchoolSerializer, SchoolDetailSerializer
from apis.filters import SchoolFilter


class SchoolListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/schools/         — รายการโรงเรียน (filter: name)
    POST /api/schools/         — สร้างโรงเรียน
    """

    queryset = School.objects.all()
    serializer_class = SchoolSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = SchoolFilter


class SchoolRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/schools/<id>/   — รายละเอียดโรงเรียน (พร้อมจำนวนห้องเรียน ครู นักเรียน)
    PUT    /api/schools/<id>/   — แก้ไขโรงเรียน (ทั้งหมด)
    PATCH  /api/schools/<id>/   — แก้ไขโรงเรียน (บางส่วน)
    DELETE /api/schools/<id>/   — ลบโรงเรียน
    """

    queryset = School.objects.prefetch_related('classrooms', 'teachers', 'students')

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return SchoolDetailSerializer
        return SchoolSerializer
