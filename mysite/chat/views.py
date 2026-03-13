from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.urls import re_path, reverse
from django.views import View
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from chat.models import Group


class LobbyView(View):
    def get(self, request):
        return render(request, 'chat/lobby.html', context={"user": request.user})

class RoomView(View):
    def get(self, request, room_name):
        room_id = Group.objects.get(name=room_name).pk
        return render(request, 'chat/chat_room.html', context={
            'room_name': room_name,
            'username': request.user.username,
            'room_id': room_id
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
