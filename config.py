
import os
import sys
from pathlib import Path


# Project directories
if getattr(sys, "frozen", False):
    if sys.platform == "win32":
        BASE_DIR = (
            Path(os.environ.get("LOCALAPPDATA", Path.home()))
            / "PersonalNotesManager"
        )

    elif sys.platform == "darwin":
        BASE_DIR = (
            Path.home()
            / "Library"
            / "Application Support"
            / "PersonalNotesManager"
        )

    else:
        BASE_DIR = (
            Path(
                os.environ.get(
                    "XDG_DATA_HOME",
                    Path.home() / ".local" / "share",
                )
            )
            / "personal-notes-manager"
        )

else:
    BASE_DIR = Path(__file__).resolve().parent


DATA_DIR = BASE_DIR / "data"


# Data files
TASKS_FILE = DATA_DIR / "tasks.txt"
SHOPPING_FILE = DATA_DIR / "shopping.txt"
REMINDERS_FILE = DATA_DIR / "reminders.txt"


# Task statuses
TASK_STATUSES = ("pending", "completed")


# Shopping statuses
SHOPPING_STATUSES = ("to_buy", "purchased")
