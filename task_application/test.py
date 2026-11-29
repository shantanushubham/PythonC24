class Task:

    # RULE1: Title must be present and should be at least 5 chars long
    # RULE2: Description must be present and should be at least 10 chars long

    def __init__(self, title, description, instance=None, **kwargs):
        self.instance = instance
        data = dict(**kwargs, title=title, description=description)
        self.validated_data = self.validate(data)
        self.save()

    def __str__(self):
        return f"Task(title={self.title}, description={self.description})"

    def validate(self, attrs):
        validated_data = {}

        if not self.instance:  # CREATE
            if not attrs.get("title", None):
                raise ValueError("Title is required")

            if len(attrs.get("title", None)) < 5:
                raise ValueError("Title must be at least 5 chars long")

            validated_data["title"] = attrs.get("title", None)

            if not attrs.get("description", None):
                raise ValueError("Description is required")

            if len(attrs.get("description", None)) < 10:
                raise ValueError("Description must be at least 10 chars long")

            validated_data["description"] = attrs.get("description", None)

        else:  # UPDATE
            title = attrs.get("title", self.instance.title)
            description = attrs.get("description", self.instance.description)
            if not title:
                raise ValueError("Title is required")
            if len(title) < 5:
                raise ValueError("Title must be at least 5 chars long")

            validated_data["title"] = title
            if not description:
                raise ValueError("Description is required")
            if len(description) < 10:
                raise ValueError("Description must be at least 10 chars long")

            validated_data["description"] = description

    def save(self):
        if not self.instance:
            self.create()
        else:
            self.update()

    def create(self):
        self.title = self.validated_data["title"]
        self.description = self.validated_data["description"]
        # Plus any extra logic to create a new task using validated_data
        # ID is auto generated

    def update(self):
        self.title = self.validated_data["title"]
        self.description = self.validated_data["description"]
        # Plus Any extra logic to update an existing task using validated_data
        # ID is used from self.instance


# CREATE A NEW TASK
task1 = Task(
    title="Buy Kiwi",
    description="Apples are good",
    **{"city": "Bengaluru", "title": "Buy"},
)
print(task1)

# We want an Update from task1 to task2
# data = {"title": "Buy Bananas", "description": "Bananas are good"}
# task2 = Task(**data, instance=task1)

# print(task2)
