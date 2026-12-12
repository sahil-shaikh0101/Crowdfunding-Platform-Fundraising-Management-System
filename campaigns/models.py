from django.db import models
from django.contrib.auth.models import User

class Campaign(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    goal_amount = models.PositiveIntegerField()
    raised_amount = models.IntegerField(default=0)
    end_date = models.DateField()
    
    # New fields
    image_url = models.URLField(blank=True, null=True)
    category = models.CharField(max_length=100, blank=True)
    location = models.CharField(max_length=100, blank=True)
    creator = models.ForeignKey(User, on_delete=models.CASCADE)
    def __str__(self):
        return self.title



