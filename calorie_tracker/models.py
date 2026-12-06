from django.db import models

# Create your models here.

class FoodEntry(models.Model):
    """
    Represents a single food item consumed on a specific day.
    """
    name = models.CharField(max_length=200)
    calories = models.PositiveIntegerField()
    date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Food Entries"

    def __str__(self):
        return f"{self.name} - {self.calories} kcal"