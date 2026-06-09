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
    # ── Schools ──────────────────────────────────────────────────
    path('v1/schools/', SchoolListCreateView.as_view(), name='school-list-create'),
    path('v1/schools/<int:pk>/', SchoolRetrieveUpdateDestroyView.as_view(), name='school-detail'),

    # ── Classrooms ───────────────────────────────────────────────
    path('v1/classrooms/', ClassroomListCreateView.as_view(), name='classroom-list-create'),
    path('v1/classrooms/<int:pk>/', ClassroomRetrieveUpdateDestroyView.as_view(), name='classroom-detail'),

    # ── Teachers ─────────────────────────────────────────────────
    path('v1/teachers/', TeacherListCreateView.as_view(), name='teacher-list-create'),
    path('v1/teachers/<int:pk>/', TeacherRetrieveUpdateDestroyView.as_view(), name='teacher-detail'),

    # ── Students ─────────────────────────────────────────────────
    path('v1/students/', StudentListCreateView.as_view(), name='student-list-create'),
    path('v1/students/<int:pk>/', StudentRetrieveUpdateDestroyView.as_view(), name='student-detail'),
]
