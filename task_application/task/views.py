import json
from typing import override
from rest_framework.decorators import api_view
from rest_framework.response import Response

import json

from rest_framework.views import APIView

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
# Method 2: Class
class TaskDetailView(APIView):

    # GET Method for getting by ID.
    # "get" is hard-coded because it is coming from the APIView class.
    @override
    def get(self, request, id):
        try:
            task = Task.objects.get(id=id)
        except Task.DoesNotExist:
            return Response({"error": "Task not found"})
        serializer = TaskSerializer(task)
        return Response(serializer.data)

    @override
    def put(self, request, id):
        try:
            task = Task.objects.get(id=id)
        except Task.DoesNotExist:
            return Response({"error": "Task not found"})
        serializer = TaskSerializer(task, data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors)
        serializer.save()
        serializer = TaskSerializer(task)
        return Response(serializer.data)

    @override
    def delete(self, request, id):
        try:
            task = Task.objects.get(id=id)
        except Task.DoesNotExist:
            return Response({"error": "Task not found"})
        task.delete()
        return Response("Deleted successfully")


class TaskListCreateView(APIView):

    def get(self, request):
        tasks = Task.objects.all()
        serializer = TaskSerializer(
            tasks, many=True
        )  # many=True means that the serializer should return a list of objects
        return Response(serializer.data)

    def post(self, request):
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
        
        serializer.save()  # or Task.objects.create(task)

        # Serialization: Convert the Python object to a type
        # that can be sent in the response (list or a dict or str or int or bool or None)
        serializer = TaskSerializer(task)
        return Response(serializer.data)
