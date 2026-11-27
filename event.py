
def register_student(student_name, seats_available):
    if seats_available > 0:
        return f"{student_name} registered successfully"
    else:
        return "Registration failed: No seats available"
