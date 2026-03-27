from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.TextField()
    creator = models.ForeignKey(User, on_delete=models.CASCADE)