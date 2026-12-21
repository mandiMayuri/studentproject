

# Create your models here.
from django.db import models

class Course(models.Model):
    course_name = models.CharField(max_length=100)
    fees = models.IntegerField()
    duration = models.CharField(max_length=50)

    def __str__(self):
        return self.course_name

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
