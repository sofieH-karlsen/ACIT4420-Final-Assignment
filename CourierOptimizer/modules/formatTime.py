from datetime import timedelta

def float_to_hhmm(float_hours: float, round_minutes: bool = True) -> str: # taken from here https://www.pythontutorials.net/blog/converting-a-float-to-hh-mm-format/
    """Convert a float (hours) to hh:mm using datetime.timedelta."""
    # Create a timedelta object for the duration
    delta = timedelta(hours=float_hours)

    # Convert to total seconds and round to nearest minute (optional)
    total_seconds = delta.total_seconds()
    if round_minutes:
        total_seconds = round(total_seconds / 60) * 60  # Round to nearest 60s

    # Handle negative values
    sign = "-" if total_seconds < 0 else ""
    abs_seconds = abs(total_seconds)

    # Calculate hours and minutes from seconds
    hours = int(abs_seconds // 3600)  # 3600 seconds = 1 hour
    minutes = int((abs_seconds % 3600) // 60)  # Remaining seconds → minutes

    return f"{sign}{hours:02d}:{minutes:02d}"