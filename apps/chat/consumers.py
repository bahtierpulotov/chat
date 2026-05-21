import json
from urllib.parse import parse_qs

from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import AccessToken

from .models import Message

User = get_user_model()


class ChatConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        self.user = await self.get_user()
        self.other_user_id = int(self.scope["url_route"]["kwargs"]["user_id"])

        if not self.user:
            await self.close()
            return

        self.room_name = Message.build_room_name(
            self.user.id,
            self.other_user_id
        )

        await self.channel_layer.group_add(
            self.room_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self, "room_name"):
            await self.channel_layer.group_discard(self.room_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        content = data.get("message")

        if not content:
            return

        message = await self.save_message(content)

        await self.channel_layer.group_send(
            self.room_name,
            {
                "type": "chat.message",
                "message": {
                    "id": message.id,
                    "content": message.content,
                    "sender": self.user.username,
                }
            }
        )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event["message"]))

    @database_sync_to_async
    def save_message(self, content):
        return Message.objects.create(
            sender=self.user,
            receiver_id=self.other_user_id,
            content=content
        )

    @database_sync_to_async
    def get_user(self):
        query = self.scope["query_string"].decode()
        token = parse_qs(query).get("token")

        if not token:
            return None

        try:
            access_token = AccessToken(token[0])
            user_id = access_token["user_id"]
            return User.objects.get(id=user_id)
        except Exception:
            return None