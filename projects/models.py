# projects/models.py
from django.contrib.auth.models import User
from django.db import models


class Project(models.Model):
    group_id = models.CharField(max_length=50)
    guide = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='guided_projects')
    synopsis = models.TextField()
    similarity_score = models.FloatField(default=0.0)
    approval_status = models.CharField(max_length=20, choices=[('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')])

class Meeting(models.Model):
    group_id = models.CharField(max_length=50)
    faculty = models.ForeignKey(User, on_delete=models.CASCADE)
    requested_time_slots = models.JSONField()
    confirmed_time = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=[('Pending', 'Pending'), ('Confirmed', 'Confirmed'), ('Rescheduled', 'Rescheduled')])

class Feedback(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    remarks = models.TextField()
    grade = models.CharField(max_length=5)
    summary = models.TextField(blank=True, null=True)
