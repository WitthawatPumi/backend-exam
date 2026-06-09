from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status

from .models import School, Classroom, Teacher, Student


class SchoolAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.school = School.objects.create(
            name='โรงเรียนทดสอบ',
            abbreviation='รร.ทดสอบ',
            address='123 ถนนทดสอบ',
        )

    def test_list_schools(self):
        url = reverse('apis:school-list-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_school(self):
        url = reverse('apis:school-list-create')
        data = {'name': 'โรงเรียนใหม่', 'abbreviation': 'รร.ใหม่', 'address': 'กรุงเทพ'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_filter_school_by_name(self):
        url = reverse('apis:school-list-create')
        response = self.client.get(url, {'name': 'ทดสอบ'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.data.get('results', response.data)
        self.assertTrue(len(results) >= 1)

    def test_school_detail_counts(self):
        Classroom.objects.create(school=self.school, year=1, room=1)
        Teacher.objects.create(school=self.school, first_name='ครู', last_name='ทดสอบ', gender='M')
        Student.objects.create(school=self.school, first_name='นักเรียน', last_name='ทดสอบ', gender='F')

        url = reverse('apis:school-detail', kwargs={'pk': self.school.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['classroom_count'], 1)
        self.assertEqual(response.data['teacher_count'], 1)
        self.assertEqual(response.data['student_count'], 1)


class ClassroomAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.school = School.objects.create(name='โรงเรียน A', abbreviation='A', address='กทม')
        self.classroom = Classroom.objects.create(school=self.school, year=1, room=1)

    def test_list_classrooms(self):
        url = reverse('apis:classroom-list-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_filter_classroom_by_school(self):
        url = reverse('apis:classroom-list-create')
        response = self.client.get(url, {'school': self.school.pk})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_classroom_detail_with_teachers_students(self):
        teacher = Teacher.objects.create(
            school=self.school, first_name='ครู', last_name='A', gender='M'
        )
        teacher.classrooms.add(self.classroom)
        Student.objects.create(
            school=self.school, classroom=self.classroom,
            first_name='นร', last_name='A', gender='F'
        )
        url = reverse('apis:classroom-detail', kwargs={'pk': self.classroom.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['teachers']), 1)
        self.assertEqual(len(response.data['students']), 1)


class TeacherAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.school = School.objects.create(name='โรงเรียน B', abbreviation='B', address='กทม')
        self.classroom = Classroom.objects.create(school=self.school, year=2, room=1)
        self.teacher = Teacher.objects.create(
            school=self.school, first_name='สมชาย', last_name='ใจดี', gender='M'
        )
        self.teacher.classrooms.add(self.classroom)

    def test_list_teachers(self):
        url = reverse('apis:teacher-list-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_filter_teacher_by_gender(self):
        url = reverse('apis:teacher-list-create')
        response = self.client.get(url, {'gender': 'M'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_teacher_detail_classrooms(self):
        url = reverse('apis:teacher-detail', kwargs={'pk': self.teacher.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['classrooms']), 1)


class StudentAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.school = School.objects.create(name='โรงเรียน C', abbreviation='C', address='กทม')
        self.classroom = Classroom.objects.create(school=self.school, year=3, room=2)
        self.student = Student.objects.create(
            school=self.school, classroom=self.classroom,
            first_name='สมหญิง', last_name='ใจงาม', gender='F'
        )

    def test_list_students(self):
        url = reverse('apis:student-list-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_filter_student_by_classroom(self):
        url = reverse('apis:student-list-create')
        response = self.client.get(url, {'classroom': self.classroom.pk})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_student_detail_classroom(self):
        url = reverse('apis:student-detail', kwargs={'pk': self.student.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsNotNone(response.data['classroom'])
        self.assertEqual(response.data['classroom']['id'], self.classroom.pk)
