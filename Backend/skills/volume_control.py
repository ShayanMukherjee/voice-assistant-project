import pyautogui

def set_volume(level):
    """
    Stable volume control using system key presses.
    Avoids Pycaw COM issues.
    """

    try:
        if level is None:
            return "Volume level missing."

        level = int(level)

        if level < 0 or level > 100:
            return "Volume must be between 0 and 100."

        # --- Reset volume down completely ---
        for _ in range(50):
            pyautogui.press("volumedown")

        # --- Raise to target level ---
        steps = int(level / 2)   # adjust sensitivity if needed
        for _ in range(steps):
            pyautogui.press("volumeup")

        return f"Volume set to {level}"

    except Exception as e:
        return f"Volume control error: {e}"
