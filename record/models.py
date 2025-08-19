from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.TextField()
    roll_no = models.CharField(max_length=50)
    subject = models.CharField(max_length=50)
    marks = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    