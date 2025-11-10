from datetime import datetime

def get_current_date():
    """Returns the current date in Month Day, Year format."""
    today = datetime.now().strftime("%B %d, %Y")
    return f"Today's date is {today}."