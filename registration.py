def register_student(student, event):
    if student in event["attendees"]:
        return False
    if len(event["attendees"]) < event["capacity"]:
        event["attendees"].append(student)
        return True
    return False