from calendar import c
from .models import Task
from rest_framework import serializers


# class TaskSerializer(serializers.Serializer):

#     id = serializers.IntegerField(read_only=True)
#     title = serializers.CharField(max_length=200)
#     description = serializers.CharField(max_length=200)
#     completed = serializers.BooleanField(default=False)
#     created_at = serializers.DateTimeField(read_only=True)
#     updated_at = serializers.DateTimeField(read_only=True)

#     # read_only=True means that the field is read only and cannot be written to

#     def create(self, validated_data):
#         return Task.objects.create(**validated_data)

#     def update(self, instance, validated_data):
#         instance.title = validated_data.get("title", instance.title)
#         instance.description = validated_data.get("description", instance.description)
#         instance.completed = validated_data.get("completed", instance.completed)
#         instance.save()
#         return instance

#     def validate(self, attrs):
#         # Validation logic
#         return attrs


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = ["title", "description", "completed"]
        read_only_fields = ["id", "created_at", "updated_at"]

    def create(self, validated_data):
        return Task.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.title = validated_data.get("title", instance.title)
        instance.description = validated_data.get("description", instance.description)
        instance.completed = validated_data.get("completed", instance.completed)
        instance.save()
        return instance

    def validate(self, attrs):
        # Validation logic
        return attrs
