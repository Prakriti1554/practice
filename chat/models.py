from django.db import models
from huggingface_hub import User


# Create your models here.
class ChatMessage(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages', null=True, blank=True)
    group_id = models.CharField(max_length=50, null=True, blank=True)
    message_text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    message_type = models.CharField(max_length=20, choices=[('text', 'Text'), ('file', 'File'), ('ai', 'AI Suggestion')])
