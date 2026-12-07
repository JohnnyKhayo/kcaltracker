from django.urls import path
from . import views

# urlpatterns = [
#     path("", views.index, name="index"),
# ]
app_name = 'calorie_tracker'

urlpatterns = [
    path("", views.home, name="home"),
    path('delete/<int:pk>/', views.delete_entry, name='delete_entry'),
    path("reset/", views.reset_day, name="reset_day"),
    path('history/', views.history, name='history'),
    path('edit/<int:pk>/', views.edit_entry, name='edit_entry'),
    path("register/", views.register, name="register"),
]