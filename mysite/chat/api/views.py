from django.http import JsonResponse
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from rest_framework.parsers import JSONParser
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from chat.api.permissions import IsMember
from chat.api.serialisers import MessageSerializer, UserSerializer, GroupSerializer
from chat.models import Message, User, Group


class MessageViewSet(ModelViewSet):
    serializer_class = MessageSerializer
    filterset_fields = ['group']
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if not self.request.user.is_authenticated:
            return Message.objects.none()
        group_ids = list(self.request.user.groups.values_list('id', flat=True))
        return Message.objects.all().filter(group__in=group_ids)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_fields = ['username']


class GroupViewSet(ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    filterset_fields = ["name"]
    permission_classes = [IsAuthenticated]

    def retrieve(self, request, *args, **kwargs):
        pk = self.kwargs.get('pk')
        group = Group.objects.get(pk=pk)
        if request.user not in group.users.all():
            return Response(status=status.HTTP_403_FORBIDDEN)
        serializer = GroupSerializer(group)
        return Response(serializer.data)

    def list(self, request, *args, **kwargs):
        queryset = Group.objects.filter(users=request.user)
        serializer = GroupSerializer(queryset, many=True)
        return Response(serializer.data)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        group = serializer.save()

        group.users.add(request.user)
        group.administrators.add(request.user)

        return Response(self.get_serializer(group).data, status=status.HTTP_201_CREATED)


    @action(detail=True, methods=['get'])
    def add_user(self, request, pk):
        user = request.user
        group = Group.objects.get(pk=pk)
        if user in group.invited_users.all():
            group.users.add(user)
            group.invited_users.remove(user)
            return JsonResponse(GroupSerializer(group).data)
        return JsonResponse({
              "status": "error",
              "code": 400,
              "message": "User not invited to group"
        })

    @action(detail=True, methods=['get'])
    def invite(self, request, pk):
        group = self.get_object()
        user = User.objects.get(id=request.query_params.get("id"))

        if request.user not in group.administrators.all():
            return JsonResponse({
                  "status": "error",
                  "code": 400,
                  "message": "User not invited to group"
            })
        else:
            group.invited_users.add(user)
            return JsonResponse({"status": "success", "user": {**UserSerializer(user).data}})