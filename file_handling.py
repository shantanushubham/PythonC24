import json
import pickle

def read_tasks():

    with open("files/task.json", "r") as file: # "r" is used to read from the file.
        content = file.read()
        return json.loads(content) # json.loads() is used to convert the JSON string into a dictionary.

def add_task(task: dict):

    tasks = read_tasks()
    tasks.append(task)

    with open("files/task.json", "w") as file: # "w" is used to write to the file.
        file.write(json.dumps(tasks, indent=2)) # json.dumps() is used to convert the dictionary into a JSON string. indent=4 is used to format the JSON string.
        print("Task added successfully")


print(read_tasks())
add_task({
    "id": 2,
    "title": "Task 2",
    "description": "Task 2 description",
    "completed": False,
    "createdAt": "2026-01-01",
    "updatedAt": "2026-01-01"
})

# Context Manager - 