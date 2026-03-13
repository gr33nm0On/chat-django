from rest_framework import serializers
from django.contrib.auth.models import User

from chat.models import Message, Group


class MessageSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Message
        fields = ['id', 'user', 'content', 'created_at', 'updated_at', 'group']
        read_only_fields = ['id', 'created_at', 'updated_at']



class GroupSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)

    class Meta:
        model = Group
        fields = ['id', 'name', 'messages']


class UserSerializer(serializers.ModelSerializer):
    groups = GroupSerializer(source='chat_groups', many=True, read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'groups']
        read_only_fields = ['id', 'username']