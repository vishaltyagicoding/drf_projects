from django.urls import path
from . import views


urlpatterns = [
    path('students/', views.studentView, name='student-list'),
    path('students/<int:pk>/', views.studentDetailView, name='student-detail'),
]