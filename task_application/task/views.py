import json
from rest_framework.decorators import api_view
from rest_framework.response import Response

import json

from task.models import Task
from task.serializers import TaskSerializer

# Create your views here.


@api_view(["POST", "GET"])
def my_api(request):
    """
    This is a test API
    """
    print("Hello World")
    return Response("Hello, from Django")


# TASKS APPLICATION

TASKS_FILE = "task/files/tasks.json"


def get_tasks():
    with open(TASKS_FILE, "r") as file:
        content = file.read()
        return json.loads(content)


def add_task(task):
    tasks = get_tasks()
    tasks.append(task)
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=2)
    return task


@api_view(["GET"])
def get_tasks_api(request):
    tasks = Task.objects.all()
    tasks_data = []
    for task in tasks:
        tasks_data.append(
            {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed,
            }
        )
    return Response(tasks_data)


@api_view(["POST"])
def add_task_api(request):
    # task = request.data # request.data is is the data sent in the request body which is a dictionary
    # add_task(task)
    # return Response(task)

    # Deserialization: Convert the request data to a Python object
    data = request.data
    serializer = TaskSerializer(
        data=data
    )  # this will validate the data and return a serializer object

    # Validation: Check if the data is valid
    if not serializer.is_valid():
        return Response(serializer.errors)
    data = serializer.validated_data
    task = Task(
        title=data["title"],
        description=data["description"],
        completed=data["completed"],
    )
    task.save()  # or Task.objects.create(task)

    # Serialization: Convert the Python object to a type
    # that can be sent in the response (list or a dict or str or int or bool or None)
    serializer = TaskSerializer(task)
    return Response(serializer.data)
