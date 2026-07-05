def generate_id(existing_ids):
    """Generate next available student ID."""
    if not existing_ids:
        return 1
    return max(existing_ids) + 1

def validate_age(age_input):
    """Validate and convert age input."""
    try:
        age = int(age_input)
        if age < 10 or age > 100:
            print("Age should be between 10 and 100.")
            return None
        return age
    except ValueError:
        print("Age must be a number.")
        return None