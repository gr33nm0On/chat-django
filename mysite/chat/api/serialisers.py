from django.db.models import ForeignKey
from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.exceptions import ValidationError

from chat.models import Message, Group

class GroupSerializer(serializers.ModelSerializer):
    users = serializers.PrimaryKeyRelatedField(
        many=True,
        read_only=True
    )
    administrators = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset = User.objects.all(),
        required=False,
        # write_only=True
    )
    invited_users = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=User.objects.all(),
        required=False,
        # write_only=True
    )

    class Meta:
        model = Group
        fields = ['id', 'name', 'users', 'administrators', 'invited_users']

    def update(self, instance, validated_data):
        user = self.context['request'].user

        restricted_fields = {'administrators', 'invited_users', 'name'}

        if restricted_fields & validated_data.keys() and user not in instance.administrators.all():
            raise ValidationError({'errors': ['You are not an administrator']})

        return super().update(instance, validated_data)


class UserSerializer(serializers.ModelSerializer):
    groups = GroupSerializer(many=True, read_only=True, source='chat_groups')
    chat_invites = GroupSerializer(many=True, read_only=True)
    class Meta:
        model = User
        fields = ['id', 'username', 'groups', 'chat_invites']
        read_only_fields = ['id', 'username']

class MessageSerializer(serializers.ModelSerializer):
    user = serializers.SerializerMethodField()

    class Meta:
        model = Message
        fields = ['id', 'user', 'content', 'created_at', 'updated_at', 'group']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_user(self, obj):
        return {
            "id": obj.user.id,
            "username": obj.user.username
        }


