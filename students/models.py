from django.db import models

class Student(models.Model):
    roll = models.IntegerField()
    name = models.CharField(max_length=100)
    class_name = models.CharField(max_length=20)
    age = models.IntegerField()
    contact = models.CharField(max_length=15)

    def __str__(self):
        return self.name
