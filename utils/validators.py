import re

def validate_name(name):
    """Validate student name"""
    if not name or len(name.strip()) < 2:
        return False, "Name must be at least 2 characters long"
    if not re.match(r'^[a-zA-Z\s]+$', name):
        return False, "Name should only contain letters and spaces"
    return True, ""

def validate_age(age):
    """Validate student age"""
    try:
        age = int(age)
        if age < 5 or age > 100:
            return False, "Age must be between 5 and 100"
        return True, ""
    except ValueError:
        return False, "Age must be a valid number"

def validate_grade(grade):
    """Validate student grade"""
    valid_grades = ['A', 'B', 'C', 'D', 'F']
    if grade not in valid_grades:
        return False, f"Grade must be one of: {', '.join(valid_grades)}"
    return True, ""

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        return False, "Invalid email format"
    return True, ""

def validate_performance(performance):
    """Validate performance level"""
    valid_performance = ['Excellent', 'Good', 'Average', 'Poor']
    if performance not in valid_performance:
        return False, f"Performance must be one of: {', '.join(valid_performance)}"
    return True, ""