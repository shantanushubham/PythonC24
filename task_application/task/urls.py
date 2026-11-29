from django.urls import path
from .views import TaskListCreateView, my_api, TaskDetailView

# Dont change the variable name "urlpatterns"
urlpatterns = [
    path("api/my-api/", my_api),
    path("api/tasks/", TaskListCreateView.as_view()),
    # path("api/tasks/<int:id>/", get_task_by_id_api), # Path Parameter: <int:id> is a path parameter that is passed to the view function\
    path("api/tasks/<int:id>/", TaskDetailView.as_view()),
    # as_view() is a method that is used to convert the view function into a class-based view.
]
