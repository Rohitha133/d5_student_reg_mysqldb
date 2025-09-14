from django.db import models

class Stu_Reg(models.Model):
    name = models.CharField(max_length=30)
    rollno = models.IntegerField()
    marks = models.IntegerField()