from django.urls import path
from apis.views.v1 import (
    SchoolListCreateView,
    SchoolRetrieveUpdateDestroyView,
    ClassroomListCreateView,
    ClassroomRetrieveUpdateDestroyView,
    TeacherListCreateView,
    TeacherRetrieveUpdateDestroyView,
    StudentListCreateView,
    StudentRetrieveUpdateDestroyView,
)

app_name = 'apis'

urlpatterns = [
    #หน้าหลัก
    # ── Schools ──────────────────────────────────────────────────
    path('schools/', SchoolListCreateView.as_view(), name='school-list-create'),
    path('schools/<int:pk>/', SchoolRetrieveUpdateDestroyView.as_view(), name='school-detail'),

    # ── Classrooms ───────────────────────────────────────────────
    path('classrooms/', ClassroomListCreateView.as_view(), name='classroom-list-create'),
    path('classrooms/<int:pk>/', ClassroomRetrieveUpdateDestroyView.as_view(), name='classroom-detail'),

    # ── Teachers ─────────────────────────────────────────────────
    path('teachers/', TeacherListCreateView.as_view(), name='teacher-list-create'),
    path('teachers/<int:pk>/', TeacherRetrieveUpdateDestroyView.as_view(), name='teacher-detail'),

    # ── Students ─────────────────────────────────────────────────
    path('students/', StudentListCreateView.as_view(), name='student-list-create'),
    path('students/<int:pk>/', StudentRetrieveUpdateDestroyView.as_view(), name='student-detail'),
]
