# notes/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('notes/', views.get_notes, name='get_notes'),
    path('notes/add/', views.add_note, name='add_note'),
    path('notes/delete/<int:pk>/', views.delete_note, name='delete_note'),
]
