import json
from rest_framework.decorators import api_view
from rest_framework.response import Response

import json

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
    tasks = get_tasks()
    return Response(tasks)


@api_view(["POST"])
def add_task_api(request):
    task = request.data # request.data is is the data sent in the request body which is a dictionary
    add_task(task)
    return Response(task)
