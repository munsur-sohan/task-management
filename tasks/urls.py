
from django.contrib import admin
from django.urls import path
from tasks.views import show_task

urlpatterns = [
    path('shoaw-task/',show_task)
]
