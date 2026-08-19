# Inside myapp/urls.py
from django.urls import path
import myapp.views as views  # Explicit import

urlpatterns = [
    path('', views.home_view, name='home'),
]