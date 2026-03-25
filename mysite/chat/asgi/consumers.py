import json

from channels.generic.websocket import AsyncWebsocketConsumer
from urllib.parse import parse_qs


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        query = parse_qs(self.scope['query_string'].decode('utf8'))
        self.user = {"user": query.get("username", ["Anonymous"])[0]}
        self.room_group_name = f"chat_{self.room_name}"

        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)
        await self.close()

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        response = {
            "type": "chat.message",
            "content": text_data_json["content"],
            "user": self.user["user"],
        }
        await self.channel_layer.group_send(self.room_group_name, response)

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            "content": event["content"],
            "user": event["user"],
        }))