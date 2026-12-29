from pathlib import Path

# Project directories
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
