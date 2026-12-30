from config import (
    DATA_DIR,
    TASKS_FILE,
    SHOPPING_FILE,
    REMINDERS_FILE,
)

from localization import set_language, translate

from utils.file_handler import initialize_data_files
from utils.input_handler import get_menu_choice

from managers.task_manager import (
    show_tasks,
    add_task,
    toggle_task,
    delete_task,
    clear_completed_tasks,
)

from managers.shopping_manager import (
    show_shopping_items,
    add_shopping_item,
    toggle_shopping_item,
    delete_shopping_item,
    clear_purchased_items,
)

from managers.reminder_manager import (
    show_reminders,
    add_reminder,
    delete_reminder,
)


def select_language() -> None:
    """Ask the user to select the application language."""

    while True:
        print("\n--- Select Language / Dil Seçimi ---")
        print("1. Türkçe")
        print("2. English")

        choice = input("Your choice / Seçiminiz: ").strip()

        if choice == "1":
            set_language("tr")
            return

        if choice == "2":
            set_language("en")
            return

        print("Invalid option. Please try again.")


def display_main_menu() -> None:
    """Display the main menu."""

    print(f"\n--- {translate('main_menu')} ---")
    print(f"1. {translate('tasks')}")
    print(f"2. {translate('shopping')}")
    print(f"3. {translate('reminders')}")
    print(f"0. {translate('exit')}")


def display_task_menu() -> None:
    """Display the task management menu."""

    print(f"\n--- {translate('task_menu')} ---")
    print(f"1. {translate('show_tasks')}")
    print(f"2. {translate('add_task')}")
    print(f"3. {translate('toggle_task')}")
    print(f"4. {translate('delete_task')}")
    print(f"5. {translate('clear_completed_tasks')}")
    print(f"0. {translate('back')}")


def display_shopping_menu() -> None:
    """Display the shopping management menu."""

    print(f"\n--- {translate('shopping_menu')} ---")
    print(f"1. {translate('show_shopping_items')}")
    print(f"2. {translate('add_shopping_item')}")
    print(f"3. {translate('toggle_shopping_item')}")
    print(f"4. {translate('delete_shopping_item')}")
    print(f"5. {translate('clear_purchased_items')}")
    print(f"0. {translate('back')}")


def display_reminder_menu() -> None:
    """Display the reminder management menu."""

    print(f"\n--- {translate('reminder_menu')} ---")
    print(f"1. {translate('show_reminders')}")
    print(f"2. {translate('add_reminder')}")
    print(f"3. {translate('delete_reminder')}")
    print(f"0. {translate('back')}")


def run_menu(menu_function, actions) -> None:
    """Run a menu using the provided display function and actions."""

    while True:
        menu_function()
        choice = get_menu_choice()

        if choice == "0":
            break

        action = actions.get(choice)

        if action is None:
            print(translate("invalid_option"))
        else:
            action()


def run_task_manager() -> None:
    """Run task management operations."""

    run_menu(
        display_task_menu,
        {
            "1": lambda: show_tasks(TASKS_FILE),
            "2": lambda: add_task(TASKS_FILE),
            "3": lambda: toggle_task(TASKS_FILE),
            "4": lambda: delete_task(TASKS_FILE),
            "5": lambda: clear_completed_tasks(TASKS_FILE),
        },
    )


def run_shopping_manager() -> None:
    """Run shopping management operations."""

    run_menu(
        display_shopping_menu,
        {
            "1": lambda: show_shopping_items(SHOPPING_FILE),
            "2": lambda: add_shopping_item(SHOPPING_FILE),
            "3": lambda: toggle_shopping_item(SHOPPING_FILE),
            "4": lambda: delete_shopping_item(SHOPPING_FILE),
            "5": lambda: clear_purchased_items(SHOPPING_FILE),
        },
    )


def run_reminder_manager() -> None:
    """Run reminder management operations."""

    run_menu(
        display_reminder_menu,
        {
            "1": lambda: show_reminders(REMINDERS_FILE),
            "2": lambda: add_reminder(REMINDERS_FILE),
            "3": lambda: delete_reminder(REMINDERS_FILE),
        },
    )


def main() -> None:
    """Start the application."""

    initialized = initialize_data_files(
        DATA_DIR,
        TASKS_FILE,
        SHOPPING_FILE,
        REMINDERS_FILE,
    )

    if not initialized:
        return

    select_language()

    run_menu(
        display_main_menu,
        {
            "1": run_task_manager,
            "2": run_shopping_manager,
            "3": run_reminder_manager,
        },
    )

    print(translate("thank_you"))



def run_application() -> None:
    """Run the application and handle graceful interruptions."""

    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print(f"\n{translate('goodbye')}")


if __name__ == "__main__":
    run_application()



import pytest


@pytest.mark.parametrize(
    "exception",
    [KeyboardInterrupt, EOFError],
)
def test_run_application_handles_interruptions(
    monkeypatch,
    capsys,
    exception,
):
    def interrupted_main():
        raise exception

    monkeypatch.setattr(app, "main", interrupted_main)

    app.run_application()

    output = capsys.readouterr().out

    assert "Exiting the application safely." in output

