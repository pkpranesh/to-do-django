from django.urls import path
from .views import todos_collection, todo_detail

urlpatterns = [
    path('todos/', todos_collection, name='todos_collection'),
    path('todos/<int:todo_id>/', todo_detail, name='todo_detail'),
]
