# ai/serializers.py
from rest_framework import serializers
from .models import AISession, AIMessage

class AISessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AISession
        fields = ['id', 'title', 'created_at', 'updated_at']

class AIMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIMessage
        fields = ['id', 'role', 'content', 'created_at']