
import json
import os
from pathlib import Path


# Application data directory

APP_DIR = Path(
    os.environ.get("LOCALAPPDATA", str(Path.home()))
) / "SysGuard"

APP_DIR.mkdir(parents=True, exist_ok=True)


CONFIG_FILE = APP_DIR / "settings.json"


DEFAULT_SETTINGS = {
    "refresh_interval": 1,
    "process_interval": 3,
    "logging_interval": 60,
    "auto_logging": True
}


def load_settings():

    settings = DEFAULT_SETTINGS.copy()

    try:

        with open(CONFIG_FILE, "r", encoding="utf-8") as file:

            saved_settings = json.load(file)

        for key, default in DEFAULT_SETTINGS.items():

            value = saved_settings.get(key, default)

            if isinstance(default, bool):

                if isinstance(value, bool):
                    settings[key] = value

            elif type(value) is int:

                if 1 <= value <= 3600:
                    settings[key] = value

    except (OSError, ValueError, AttributeError):

        pass

    return settings


def save_settings(settings):

    temporary_file = CONFIG_FILE.with_suffix(".tmp")

    with open(temporary_file, "w", encoding="utf-8") as file:

        json.dump(settings, file, indent=4)

    temporary_file.replace(CONFIG_FILE)
