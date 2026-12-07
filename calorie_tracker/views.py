from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib import messages
from .models import FoodEntry
from .forms import FoodEntryForm
from django.db import models
from django.db.models import Sum
from datetime import timedelta

def home(request):
    """
    Display today's food entries, total calories, and handle new entries.
    """
    today = timezone.localdate()  # More timezone-aware than timezone.now().date()
    entries = FoodEntry.objects.filter(date=today)
    total_calories = entries.aggregate(total=models.Sum('calories'))['total'] or 0


    if request.method == 'POST':
        form = FoodEntryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Food item added successfully.")
            return redirect('calorie_tracker:home')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = FoodEntryForm()

    context = {
        'entries': entries,
        'total_calories': total_calories,
        'form': form,
        'today': today,
    }
    return render(request, 'home.html', context)


def delete_entry(request, pk):
    """
    Delete a single food entry (only via POST for safety).
    """
    entry = get_object_or_404(FoodEntry, pk=pk)
    if request.method == 'POST':
        entry.delete()
        messages.success(request, f"'{entry.name}' deleted.")
    else:
        messages.error(request, "Invalid request method.")
    return redirect('calorie_tracker:home')

def reset_day(request):
    """
    Clear all entries for today (POST only).
    """
    if request.method == 'POST':
        today = timezone.localdate()
        deleted_count, _ = FoodEntry.objects.filter(date=today).delete()
        messages.success(request, f"Reset complete. {deleted_count} item(s) removed.")
    else:
        messages.error(request, "Invalid request method.")
    return redirect('calorie_tracker:home')

# history
def history(request):
    """
    Show daily calorie totals for the past 30 days.
    """
    today = timezone.localdate()
    start_date = today - timedelta(days=30)

    daily_totals = (
        FoodEntry.objects
        .filter(date__gte=start_date)
        .values('date')
        .annotate(total_calories=Sum('calories'))
        .order_by('-date')
    )

    context = {'daily_totals': daily_totals,}
    return render(request, 'history.html', context)

def edit_entry(request, pk):
    """
    Edit an existing food entry.
    """
    entry = get_object_or_404(FoodEntry, pk=pk)
    
    if request.method == 'POST':
        form = FoodEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, "Food item updated successfully.")
            return redirect('calorie_tracker:home')
    else:
        form = FoodEntryForm(instance=entry)
    
    context = {
        'form': form,
        'entry': entry,
    }
    return render(request, 'edit_entry.html', context)