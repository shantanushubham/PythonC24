from django.db import models


# Create your models here.
class Task(models.Model):

    title = models.CharField(max_length=200)
    description = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)

    # auto_now_add: set the field to the current date and time when the object is created
    created_at = models.DateTimeField(auto_now_add=True)

    # auto_now: set the field to the current date and time when the object is updated
    updated_at = models.DateTimeField(auto_now=True)


# SELECT * FROM task_task; RAW QUERY
# We use ORM (Object Relational Mapping) to interact with the database.
# ORM is a software or a tool that allows us to interact with the database using objects without using raw SQL queries.

# SELECT * FROM task_task; == Task.objects.all()
# SELECT * FROM task_task WHERE id = 1; == Task.objects.get(id=1) or Task.objects.get(pk=1) but Task.objects.filter(id=1) a list of 1 object with the same data.
# SELECT * FROM task_task WHERE completed = True; == Task.objects.filter(completed=True)
# SELECT title FROM task_task; == Task.objects.values_list('title', flat=True) or Task.objects.only('title') or Task.objects.values('title')
# SELECT * FROM task_task WHERE title LIKE '%test%'; == Task.objects.filter(title__icontains='test')
# SELECT * FROM task_task WHERE created_at > '2026-01-01'; == Task.objects.filter(created_at__gt='2026-01-01')
# SELECT * FROM task_task ORDER BY created_at DESC; == Task.objects.order_by('-created_at')
# SELECT * FROM task_task WHERE title IN ('task1', 'task2', 'task3'); == Task.objects.filter(title__in=['task1', 'task2', 'task3'])
# SELECT * FROM task_task WHERE title = 'Buy Mangoes' OR description = 'Buy Apples'; == Task.objects.filter(Q(title="Buy Mangoes") | Q(description="Buy Apples"))

# Q = Query in Python
# | = OR