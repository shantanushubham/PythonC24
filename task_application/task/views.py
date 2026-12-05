from typing import override
from rest_framework import mixins, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response

import json

from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet, ViewSet
from task.models import Task
from task.serializers import TaskSerializer

# Create your views here.


@api_view(["GET"])
def my_api(request):
    """
    This is a test API
    """
    params = request.query_params
    if not params.get("a") or not params.get("b"):
        return Response({"error": "a and b are required"})
    a = int(params.get("a"))
    b = int(params.get("b"))
    return Response(a + b, status=status.HTTP_200_OK)


# TASKS APPLICATION
# Method 2: Class
# class TaskDetailView(APIView):

#     # GET Method for getting by ID.
#     # "get" is hard-coded because it is coming from the APIView class.
#     @override
#     def get(self, request, id):
#         try:
#             task = Task.objects.get(id=id)
#         except Task.DoesNotExist:
#             return Response(
#                 {"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND
#             )
#         serializer = TaskSerializer(task)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     @override
#     def put(self, request, id):
#         try:
#             task = Task.objects.get(id=id)
#         except Task.DoesNotExist:
#             return Response(
#                 {"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND
#             )
#         serializer = TaskSerializer(task, data=request.data)
#         if not serializer.is_valid():
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         serializer.save()
#         serializer = TaskSerializer(task)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     @override
#     def delete(self, request, id):
#         try:
#             task = Task.objects.get(id=id)
#         except Task.DoesNotExist:
#             return Response(
#                 {"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND
#             )
#         task.delete()
#         return Response("Deleted successfully", status=status.HTTP_204_NO_CONTENT)


# class TaskListCreateView(APIView):

#     def get(self, request):
#         tasks = Task.objects.all()
#         serializer = TaskSerializer(
#             tasks, many=True
#         )  # many=True means that the serializer should return a list of objects
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     def post(self, request):
#         # task = request.data # request.data is is the data sent in the request body which is a dictionary
#         # add_task(task)
#         # return Response(task)

#         # Deserialization: Convert the request data to a Python object
#         data = request.data
#         serializer = TaskSerializer(
#             data=data
#         )  # this will validate the data and return a serializer object

#         # Validation: Check if the data is valid
#         if not serializer.is_valid():
#             return Response(serializer.errors)

#         serializer.save()  # or Task.objects.create(task)

#         # Serialization: Convert the Python object to a type
#         # that can be sent in the response (list or a dict or str or int or bool or None)
#         return Response(serializer.data, status=status.HTTP_201_CREATED)


# class TaskViewSet(ViewSet):

#     # 1. Create a task - POST
#     @override
#     def create(self, request):
#         data = request.data
#         serializer = TaskSerializer(data=data)
#         if not serializer.is_valid():
#             return Response(serializer.errors)

#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)

#     # 2. Get a task by ID - GET
#     @override
#     def retrieve(self, request, pk=None):
#         try:
#             task = Task.objects.get(id=pk)
#         except Task.DoesNotExist:
#             return Response(
#                 {"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND
#             )
#         serializer = TaskSerializer(task)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     # 3. List all tasks - GET
#     @override
#     def list(self, request):
#         tasks = Task.objects.all()
#         serializer = TaskSerializer(
#             tasks, many=True
#         )  # many=True means that the serializer should return a list of objects
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     # 4. Update a task - PUT
#     @override
#     def update(self, request, pk=None):
#         try:
#             task = Task.objects.get(id=pk)
#         except Task.DoesNotExist:
#             return Response(
#                 {"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND
#             )
#         serializer = TaskSerializer(task, data=request.data)
#         if not serializer.is_valid():
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         serializer.save()
#         serializer = TaskSerializer(task)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     # 5. Delete a task - DELETE
#     @override
#     def destroy(self, request, pk=None):
#         try:
#             task = Task.objects.get(id=pk)
#         except Task.DoesNotExist:
#             return Response(
#                 {"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND
#             )
#         task.delete()
#         return Response("Deleted successfully", status=status.HTTP_204_NO_CONTENT)

#     # 6. Partial update a task - PATCH
#     @override
#     def partial_update(self, request, pk=None):
#         try:
#             task = Task.objects.get(id=pk)
#         except Task.DoesNotExist:
#             return Response(
#                 {"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND
#             )
#         serializer = TaskSerializer(task, data=request.data, partial=True)
#         if not serializer.is_valid():
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         serializer.save()
#         serializer = TaskSerializer(task)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     # 7. Get task list by status
#     # GET -> /task/api/tasks/get_task_list_by_status/
#     @action(detail=False, methods=["GET"])
#     def get_task_list_by_status(self, request):
#         task_status = request.query_params.get("status")
#         if not task_status:
#             return Response(
#                 {"error": "Status is required"}, status=status.HTTP_400_BAD_REQUEST
#             )
#         if task_status not in ["pending", "completed"]:
#             return Response(
#                 {"error": "Status must be either pending or completed"},
#                 status=status.HTTP_400_BAD_REQUEST,
#             )
#         tasks = Task.objects.filter(completed=task_status == "completed")
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)


class TaskViewSet(ModelViewSet):
# class TaskViewSet(mixins.CreateModelMixin, mixins.RetrieveModelMixin):

    # ModelViewSet implements 6 methods: create, retrieve, list, update, destroy, partial_update for a given model.

    # queryset is the set of objects that the viewset will operate on.

    # 1. queryset
    # 2. serializer_class

    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    def get_queryset(self):
        #    Sitution 1. If query param "a" = true, then query on all DB, else query only on completed tasks
        # if self.request.query_params.get("a") == "true":
        #     return Task.objects.all()
        # else:
        #     return Task.objects.filter(completed=True)
        return self.queryset

    # 7. Get task list by status
    # GET -> /task/api/tasks/get_task_list_by_status/
    @action(detail=False, methods=["GET"])
    def get_task_list_by_status(self, request):
        task_status = request.query_params.get("status")
        if not task_status:
            return Response(
                {"error": "Status is required"}, status=status.HTTP_400_BAD_REQUEST
            )
        if task_status not in ["pending", "completed"]:
            return Response(
                {"error": "Status must be either pending or completed"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        tasks = Task.objects.filter(completed=task_status == "completed")
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
