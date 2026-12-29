from pathlib import Path

from localization import translate
from utils.file_handler import load_text_list, save_text_list
from utils.input_handler import get_item_index


def _display_reminders(reminders: list[str]) -> None:
    """Display reminders from an already loaded list."""

    if not reminders:
        print(translate("no_reminders_found"))
        return

    for number, reminder in enumerate(reminders, start=1):
        print(f"{number}. {reminder}")


def show_reminders(file_path: Path) -> None:
    """Display all reminders."""

    reminders = load_text_list(file_path)
    _display_reminders(reminders)


def add_reminder(file_path: Path) -> None:
    """Add a new reminder."""

    reminders = load_text_list(file_path)

    reminder = input(translate("enter_new_reminder")).strip()

    if not reminder:
        print(translate("reminder_cannot_be_empty"))
        return

    reminders.append(reminder)

    if save_text_list(file_path, reminders):
        print(translate("reminder_added_successfully"))


def delete_reminder(file_path: Path) -> None:
    """Delete a reminder."""

    reminders = load_text_list(file_path)

    if not reminders:
        print(translate("no_reminders_found"))
        return

    _display_reminders(reminders)

    index = get_item_index(len(reminders))

    if index == -1:
        return

    deleted_reminder = reminders.pop(index)

    if save_text_list(file_path, reminders):
        print(
            translate("reminder_deleted_successfully").format(reminder=deleted_reminder)
        )
