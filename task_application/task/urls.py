from django.urls import path
from .views import my_api, get_tasks_api, add_task_api

# Dont change the variable name "urlpatterns"
urlpatterns = [
    path("api/my-api/", my_api),
    path("api/tasks/", get_tasks_api),
    path("api/tasks/add/", add_task_api),
]
