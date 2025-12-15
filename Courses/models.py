from django.db import models
from django.contrib.auth.models import User 
# Create your models here.
class Courses(models.Model):
    
    name = models.CharField(
        max_length= 255,
        unique= True,
        verbose_name= "Course Name"
    )
    
    max_student = models.PositiveIntegerField(
        default=0,
        verbose_name="Total Capacity"
    )
    
    teacher =  models.ManyToManyField(
        User,
        related_name='Taught_Courses',
        limit_choices_to={'groups__name': 'Teachers'}
        
    )
    
    class Meta:
       verbose_name = "Course"
       verbose_name_plural = "Courses"