from asyncio import Task
from rest_framework import serializers


class TaskSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=200)
    description = serializers.CharField(max_length=200)
    completed = serializers.BooleanField(default=False)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    # read_only=True means that the field is read only and cannot be written to

    def create(self, validated_data):
        return Task.objects.create(**validated_data)

    def validate(self, attrs):
        # Validation logic
        return attrs
