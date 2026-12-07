from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.contrib import messages
from django.db.models import Sum
from datetime import timedelta
from .models import FoodEntry
from .forms import RegisterForm, FoodEntryForm

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully.")
            return redirect("calorie_tracker:home")
    else:
        form = RegisterForm()
    return render(request, "register.html", {"form": form})

@login_required
def home(request):
    today = timezone.localdate()
    entries = FoodEntry.objects.filter(user=request.user, date=today)
    total_calories = entries.aggregate(total=Sum("calories"))["total"] or 0

    if request.method == "POST":
        form = FoodEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            messages.success(request, "Food item added successfully.")
            return redirect("calorie_tracker:home")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = FoodEntryForm()

    context = {
        "entries": entries,
        "total_calories": total_calories,
        "form": form,
        "today": today,
    }
    return render(request, "home.html", context)

@login_required
def delete_entry(request, pk):
    entry = get_object_or_404(FoodEntry, pk=pk, user=request.user)
    if request.method == "POST":
        entry.delete()
        messages.success(request, f"'{entry.name}' deleted.")
    return redirect("calorie_tracker:home")

@login_required
def reset_day(request):
    if request.method == "POST":
        today = timezone.localdate()
        deleted_count, _ = FoodEntry.objects.filter(user=request.user, date=today).delete()
        messages.success(request, f"Reset complete. {deleted_count} item(s) removed.")
    return redirect("calorie_tracker:home")

@login_required
def history(request):
    today = timezone.localdate()
    start_date = today - timedelta(days=30)

    daily_totals = (
        FoodEntry.objects
        .filter(user=request.user, date__gte=start_date)
        .values("date")
        .annotate(total_calories=Sum("calories"))
        .order_by("-date")
    )

    return render(request, "history.html", {"daily_totals": daily_totals})

@login_required
def edit_entry(request, pk):
    entry = get_object_or_404(FoodEntry, pk=pk, user=request.user)

    if request.method == "POST":
        form = FoodEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, "Food item updated successfully.")
            return redirect("calorie_tracker:home")
    else:
        form = FoodEntryForm(instance=entry)

    return render(request, "edit_entry.html", {"form": form, "entry": entry})