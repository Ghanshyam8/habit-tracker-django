from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Habit(models.Model):
    habit_name = models.CharField(max_length=155)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    
    
class Habitlog(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE)
    date = models.DateField()
    is_completed = models.BooleanField(default=False)