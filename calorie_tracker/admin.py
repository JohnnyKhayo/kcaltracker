from django.contrib import admin
from .models import FoodEntry

# Register your models here
@admin.register(FoodEntry)
class FoodEntryAdmin(admin.ModelAdmin):
    search_fields = ["name"]
    list_filter = ["date",]
    list_display = ["name", "calories", "date", "created_at"]
