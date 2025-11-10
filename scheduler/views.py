# scheduler/views.py

from django.contrib.auth.models import User
from django.shortcuts import render

from project_portal.projects.models import Meeting

from .utils import get_faculty_timetable, suggest_best_slot


def request_meeting(request):
    group_id = request.POST['group_id']
    slots = request.POST.getlist('slots')  # e.g. ['2025-09-03 10:00', '2025-09-03 14:00']
    faculty = User.objects.get(id=request.POST['faculty_id'])
    timetable = get_faculty_timetable(faculty)

    best_slot = suggest_best_slot(timetable, slots)
    Meeting.objects.create(
        group_id=group_id,
        faculty=faculty,
        requested_time_slots=slots,
        confirmed_time=best_slot,
        status='Pending'
    )
    return render(request, 'scheduler/meeting_confirmed.html', {'slot': best_slot})
