from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet

from chat.api.serialisers import MessageSerializer, UserSerializer, GroupSerializer
from chat.models import Message, User, Group


class MessageViewSet(ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    filterset_fields = ['group']

    @action(detail=True, methods=['get'])
    def user(self, request, pk=None):
        user = User.objects.get(pk=pk)
        return Response({'user': UserSerializer(user).data})

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_permissions(self):
        permissions_classes = [AllowAny]
        if self.action == 'user':
            print("PERMISSION FOR USER ACTION")

        return [permission() for permission in permissions_classes]

class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_permissions(self):
        permissions_classes = [AllowAny]
        if self.action in ('update', 'partial_update', 'destroy'):
            permissions_classes = [IsAuthenticated]

class GroupViewSet(ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    filterset_fields = ["name"]
    permission_classes = [IsAuthenticatedOrReadOnly]