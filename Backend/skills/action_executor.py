from skills.open_app import run as open_app
from skills.volume_control import set_volume
from skills.system_control import lock_pc

def execute(actions):

    results = []

    for action in actions:
        t = action.get("type")

        if t == "open_app":
            results.append(open_app(action.get("app")))

        elif t == "set_volume":
            results.append(set_volume(int(action.get("level"))))

        elif t == "lock_pc":
            results.append(lock_pc())

    return " | ".join(results)
