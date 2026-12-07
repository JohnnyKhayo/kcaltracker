from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class FoodEntry(models.Model):
    """
    Represents a single food item consumed on a specific day.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='food_entries')
    name = models.CharField(max_length=200)
    calories = models.PositiveIntegerField()
    date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Food Entries"

    def __str__(self):
        return f"{self.name} - {self.calories} kcal"

from django.db import models
from django.contrib.auth.models import User

class FoodEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='food_entries', null=True, blank=True)
    name = models.CharField(max_length=200)
    calories = models.PositiveIntegerField()
    date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.calories} kcal"
