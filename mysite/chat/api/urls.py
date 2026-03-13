from django.urls import path, include, re_path
from rest_framework.routers import DefaultRouter

import chat.api.views
from chat.api.views import MessageViewSet, UserViewSet, GroupViewSet
from chat.views import RegisterView

router = DefaultRouter()
router.register('message', MessageViewSet)
router.register('user', UserViewSet)
router.register('group', GroupViewSet)

urlpatterns = [
    path('', include(router.urls)),
]