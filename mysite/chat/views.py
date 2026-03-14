from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect
from django.urls import re_path, reverse
from django.views import View
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from rest_framework import status
from rest_framework.response import Response

from chat.models import Group


class LobbyView(View):
    def get(self, request):
        return render(request, 'chat/lobby.html', context={"user": request.user})

class RoomView(View):
    def get(self, request, room_name):
        group = Group.objects.get(name=room_name)
        room_id = group.pk
        administrators = group.administrators.all()
        if request.user not in group.users.all():
            return HttpResponseForbidden()
        return render(request, 'chat/chat_room.html', context={
            'room_name': room_name,
            'username': request.user.username,
            'room_id': room_id,
            'administrators': administrators,
        })

class RegisterView(View):
    def get(self, request):
        form = UserCreationForm()
        return render(request, "chat/register.html", context={
            "form": form,
        })

    def post(self, request):
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('lobby_view')

        return render(request, "chat/register.html", context={"form": form})

class LoginView(View):
    def get(self, request):
        form = AuthenticationForm()
        return render(request, "chat/login.html", context={
            "form": form,
        })

    def post(self, request):
        form = AuthenticationForm(request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('lobby_view')
        return render(request, "chat/login.html", context={"form": form})
