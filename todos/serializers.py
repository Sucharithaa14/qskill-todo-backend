from rest_framework import serializers
from .models import Todo


class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = [
            'id', 'title', 'description', 'is_completed',
            'priority', 'due_date', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class TodoUpdateSerializer(serializers.ModelSerializer):
    """Serializer for partial updates — all fields optional."""
    class Meta:
        model = Todo
        fields = ['title', 'description', 'priority', 'due_date']
