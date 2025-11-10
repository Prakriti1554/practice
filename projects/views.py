# projects/views.py
from ai_services.feedback import generate_feedback
from django.shortcuts import render

from project_portal.projects.models import Feedback, Project


def submit_feedback(request, project_id):
    project = Project.objects.get(id=project_id)
    remarks = request.POST['remarks']
    grade = request.POST['grade']
    summary = generate_feedback(project.synopsis)

    Feedback.objects.create(project=project, remarks=remarks, grade=grade, summary=summary)

# Create your views here.
