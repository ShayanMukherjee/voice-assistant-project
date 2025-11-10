from datetime import datetime

def get_current_day():
    """Returns the current day of the week."""
    day = datetime.now().strftime("%A")
    return f"Today is {day}."