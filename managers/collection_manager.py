from pathlib import Path

from utils.file_handler import load_json_data, save_json_data
from utils.input_handler import get_item_index


def _display_items(
    items: dict[str, str],
    statuses: tuple[str, str],
    item_label: str,
) -> None:
    """Display items from an already loaded dictionary."""

    if not items:
        print(f"No {item_label}s found.")
        return

    for number, (name, status) in enumerate(items.items(), start=1):
        mark = "X" if status == statuses[1] else " "
        print(f"{number}. [{mark}] {name} - {status}")


def show_items(
    file_path: Path,
    statuses: tuple[str, str],
    item_label: str,
) -> None:
    """Display all items in a collection."""

    items = load_json_data(file_path)
    _display_items(items, statuses, item_label)


def add_item(
    file_path: Path,
    statuses: tuple[str, str],
    item_label: str,
) -> None:
    """Add a new item to a collection."""

    items = load_json_data(file_path)
    name = input(f"Enter a new {item_label}: ").strip()

    if not name:
        print("Item cannot be empty.")
        return

    if any(existing_name.casefold() == name.casefold() for existing_name in items):
        print("This item already exists.")
        return

    items[name] = statuses[0]

    if save_json_data(file_path, items):
        print("Item added successfully.")


def toggle_item(
    file_path: Path,
    statuses: tuple[str, str],
    item_label: str,
) -> None:
    """Change an item's status."""

    items = load_json_data(file_path)

    if not items:
        print(f"No {item_label}s found.")
        return

    _display_items(items, statuses, item_label)

    index = get_item_index(len(items))

    if index == -1:
        return

    item_name = list(items.keys())[index]

    if items[item_name] == statuses[0]:
        items[item_name] = statuses[1]
    else:
        items[item_name] = statuses[0]

    if save_json_data(file_path, items):
        print(f"{item_label.capitalize()} status updated.")


def delete_item(
    file_path: Path,
    statuses: tuple[str, str],
    item_label: str,
) -> None:
    """Delete an item from a collection."""

    items = load_json_data(file_path)

    if not items:
        print(f"No {item_label}s found.")
        return

    _display_items(items, statuses, item_label)

    index = get_item_index(len(items))

    if index == -1:
        return

    item_name = list(items.keys())[index]
    del items[item_name]

    if save_json_data(file_path, items):
        print(f"{item_label.capitalize()} deleted successfully.")


def clear_completed_items(
    file_path: Path,
    statuses: tuple[str, str],
    item_label: str,
) -> None:
    """Delete all completed items from a collection."""

    items = load_json_data(file_path)

    if not items:
        print(f"No {item_label}s found.")
        return

    completed_items = [name for name, status in items.items() if status == statuses[1]]

    if not completed_items:
        print(f"No completed {item_label}s found.")
        return

    for name in completed_items:
        del items[name]

    if save_json_data(file_path, items):
        print(f"{len(completed_items)} completed {item_label}(s) deleted.")
