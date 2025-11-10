# scheduler/utils.py
from datetime import datetime


def suggest_best_slot(faculty_timetable, requested_slots):
    available = [slot for slot in requested_slots if slot in faculty_timetable.get('free_slots', [])]
    return available[0] if available else None
# scheduler/utils.py

def get_faculty_timetable(faculty):
    # Mocked timetable for demonstration
    return {
        'free_slots': [
            '2025-09-03 10:00',
            '2025-09-03 14:00',
            '2025-09-04 11:00'
        ]
    }
