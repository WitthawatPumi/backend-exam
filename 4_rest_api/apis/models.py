from django.db import models


class School(models.Model):
    name = models.CharField(max_length=255, verbose_name='ชื่อโรงเรียน')
    abbreviation = models.CharField(max_length=50, verbose_name='ตัวย่อชื่อโรงเรียน')
    address = models.TextField(verbose_name='ที่อยู่')

    class Meta:
        verbose_name = 'โรงเรียน'
        verbose_name_plural = 'โรงเรียน'
        ordering = ['id']

    def __str__(self):
        return self.name


class Classroom(models.Model):
    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name='classrooms',
        verbose_name='โรงเรียน',
    )
    year = models.PositiveSmallIntegerField(verbose_name='ชั้นปี')
    room = models.PositiveSmallIntegerField(verbose_name='ทับ')

    class Meta:
        verbose_name = 'ห้องเรียน'
        verbose_name_plural = 'ห้องเรียน'
        unique_together = ('school', 'year', 'room')
        ordering = ['school', 'year', 'room']

    def __str__(self):
        return f'ปี {self.year}/{self.room} - {self.school.abbreviation}'


class Teacher(models.Model):
    GENDER_CHOICES = [
        ('M', 'ชาย'),
        ('F', 'หญิง'),
        ('O', 'อื่น ๆ'),
    ]

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name='teachers',
        verbose_name='โรงเรียน',
    )
    classrooms = models.ManyToManyField(
        Classroom,
        related_name='teachers',
        blank=True,
        verbose_name='ห้องเรียน',
    )
    first_name = models.CharField(max_length=100, verbose_name='ชื่อ')
    last_name = models.CharField(max_length=100, verbose_name='นามสกุล')
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, verbose_name='เพศ')

    class Meta:
        verbose_name = 'ครู'
        verbose_name_plural = 'ครู'
        ordering = ['id']

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class Student(models.Model):
    GENDER_CHOICES = [
        ('M', 'ชาย'),
        ('F', 'หญิง'),
        ('O', 'อื่น ๆ'),
    ]

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name='students',
        verbose_name='โรงเรียน',
    )
    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='students',
        verbose_name='ห้องเรียน',
    )
    first_name = models.CharField(max_length=100, verbose_name='ชื่อ')
    last_name = models.CharField(max_length=100, verbose_name='นามสกุล')
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, verbose_name='เพศ')

    class Meta:
        verbose_name = 'นักเรียน'
        verbose_name_plural = 'นักเรียน'
        ordering = ['id']

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
