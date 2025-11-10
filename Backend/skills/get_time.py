from datetime import datetime

def get_current_time():
    """Returns the current time in H:M AM/PM format."""
    now = datetime.now().strftime("%I:%M %p")
    return f"The current time is {now}."