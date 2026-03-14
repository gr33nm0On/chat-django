from django.contrib.auth.models import User
from django.db import models

class Group(models.Model):
    users = models.ManyToManyField(User, related_name='chat_groups', null=True, blank=True)
    administrators = models.ManyToManyField(User, null=True, blank=True)
    invited_users = models.ManyToManyField(User, related_name='chat_invites', null=True, blank=True)
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)


class Message(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='messages')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)