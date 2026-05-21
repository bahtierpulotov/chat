from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Message


User = get_user_model()


class MessageSerializer(serializers.ModelSerializer):
    sender = serializers.StringRelatedField()
    receiver = serializers.StringRelatedField()

    class Meta:
        model = Message
        fields = ["id", "sender", "receiver", "content", "created_at"]