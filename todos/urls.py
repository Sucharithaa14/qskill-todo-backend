from django.urls import path
from . import views

urlpatterns = [
    path('', views.todo_list_create, name='todo-list-create'),
    path('<int:pk>/', views.todo_detail, name='todo-detail'),
    path('<int:pk>/complete/', views.todo_mark_complete, name='todo-mark-complete'),
    path('<int:pk>/incomplete/', views.todo_mark_incomplete, name='todo-mark-incomplete'),
    path('clear-completed/', views.todo_clear_completed, name='todo-clear-completed'),
]
