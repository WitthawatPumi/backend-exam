from .school import SchoolListCreateView, SchoolRetrieveUpdateDestroyView
from .classroom import ClassroomListCreateView, ClassroomRetrieveUpdateDestroyView
from .teacher import TeacherListCreateView, TeacherRetrieveUpdateDestroyView
from .student import StudentListCreateView, StudentRetrieveUpdateDestroyView

__all__ = [
    'SchoolListCreateView',
    'SchoolRetrieveUpdateDestroyView',
    'ClassroomListCreateView',
    'ClassroomRetrieveUpdateDestroyView',
    'TeacherListCreateView',
    'TeacherRetrieveUpdateDestroyView',
    'StudentListCreateView',
    'StudentRetrieveUpdateDestroyView',
]
