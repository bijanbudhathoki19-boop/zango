from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=50)
    age = models.PositiveIntegerField()
    student_id = models.CharField(max_length=20, unique = True)
    email = models.EmailField()
    enrolled_date = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return self.name