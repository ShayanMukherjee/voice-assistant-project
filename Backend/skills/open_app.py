import os
import subprocess

# ⭐ Start Menu locations
START_MENU_PATHS = [
    os.path.expandvars(r"%ProgramData%\Microsoft\Windows\Start Menu\Programs"),
    os.path.expandvars(r"%AppData%\Microsoft\Windows\Start Menu\Programs"),
]

def find_app_shortcut(app_name):
    app_name = app_name.lower()

    for base_path in START_MENU_PATHS:
        for root, dirs, files in os.walk(base_path):
            for file in files:
                if file.lower().endswith(".lnk") and app_name in file.lower():
                    return os.path.join(root, file)
    return None


def run(app_name):
    try:
        if not app_name:
            return "No app specified."

        app_name = app_name.lower()

        # --- 1️⃣ Try start menu shortcut ---
        shortcut = find_app_shortcut(app_name)

        if shortcut:
            subprocess.Popen(f'start "" "{shortcut}"', shell=True)
            return f"Opening {app_name}"

        # --- 2️⃣ Fallback generic launcher ---
        subprocess.Popen(f'start "" "{app_name}"', shell=True)
        return f"Trying to open {app_name}"

    except Exception as e:
        return f"App launch error: {e}"
