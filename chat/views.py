import json

from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt

from .models import ChatMessage


# 🔹 Fetch messages by group_id
@login_required
def fetch_group_messages(request, group_id):
    messages = ChatMessage.objects.filter(group_id=group_id).order_by('timestamp')
    data = [{
        'sender': msg.sender.username,
        'receiver': msg.receiver.username if msg.receiver else None,
        'text': msg.message_text,
        'timestamp': msg.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
        'type': msg.message_type
    } for msg in messages]
    return JsonResponse({'messages': data})


# 🔹 Fetch messages between two users (optional)
@login_required
def fetch_direct_messages(request, user_id):
    other_user = User.objects.get(id=user_id)
    messages = ChatMessage.objects.filter(
        sender__in=[request.user, other_user],
        receiver__in=[request.user, other_user]
    ).order_by('timestamp')
    data = [{
        'sender': msg.sender.username,
        'receiver': msg.receiver.username,
        'text': msg.message_text,
        'timestamp': msg.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
        'type': msg.message_type
    } for msg in messages]
    return JsonResponse({'messages': data})


# 🔹 Save a new message
@csrf_exempt
@login_required
def save_message(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        sender = request.user
        receiver_id = data.get('receiver_id')
        group_id = data.get('group_id')
        text = data.get('message')
        msg_type = data.get('message_type', 'text')

        receiver = User.objects.get(id=receiver_id) if receiver_id else None

        ChatMessage.objects.create(
            sender=sender,
            receiver=receiver,
            group_id=group_id,
            message_text=text,
            message_type=msg_type,
            timestamp=timezone.now()
        )
        return JsonResponse({'status': 'Message saved'})
    return JsonResponse({'error': 'Invalid request'}, status=400)
