from django.urls import path
from . import views
from .views import LoginView

urlpatterns = [
    path('chat/<str:room_name>/', views.RoomView.as_view(), name='room_view'),
    path('lobby/', views.LobbyView.as_view(), name='lobby_view'),
    path('register/', views.RegisterView.as_view(), name='register_view'),
    path('login/', views.LoginView.as_view(), name='login_view'),
    path('logout/', views.LogoutView.as_view(), name='logout_view'),
]