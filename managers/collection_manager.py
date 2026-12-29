from pathlib import Path

from localization import translate
from utils.file_handler import load_json_data, save_json_data
from utils.input_handler import get_item_index


def _translate_status(status: str) -> str:
    """Return the translated status."""

    status_key = {
        "pending": "pending",
        "completed": "completed",
        "to_buy": "to_buy",
        "purchased": "purchased",
    }.get(status)

    if status_key is None:
        return status

    return translate(status_key)


def _display_items(
    items: dict[str, str],
    statuses: tuple[str, str],
    item_label: str,
) -> None:
    """Display items from an already loaded dictionary."""

    if not items:
        print(translate("no_items_found").format(item_label=item_label))
        return

    for number, (name, status) in enumerate(items.items(), start=1):
        mark = "X" if status == statuses[1] else " "
        displayed_status = _translate_status(status)

        print(f"{number}. [{mark}] {name} - {displayed_status}")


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
    name = input(translate("enter_new_item").format(item_label=item_label)).strip()

    if not name:
        print(translate("item_cannot_be_empty"))
        return

    if any(existing_name.casefold() == name.casefold() for existing_name in items):
        print(translate("item_already_exists"))
        return

    items[name] = statuses[0]

    if save_json_data(file_path, items):
        print(translate("item_added_successfully"))


def toggle_item(
    file_path: Path,
    statuses: tuple[str, str],
    item_label: str,
) -> None:
    """Change an item's status."""

    items = load_json_data(file_path)

    if not items:
        print(translate("no_items_found").format(item_label=item_label))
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
        print(
            translate("item_status_updated").format(item_label=item_label.capitalize())
        )


def delete_item(
    file_path: Path,
    statuses: tuple[str, str],
    item_label: str,
) -> None:
    """Delete an item from a collection."""

    items = load_json_data(file_path)

    if not items:
        print(translate("no_items_found").format(item_label=item_label))
        return

    _display_items(items, statuses, item_label)

    index = get_item_index(len(items))

    if index == -1:
        return

    item_name = list(items.keys())[index]
    del items[item_name]

    if save_json_data(file_path, items):
        print(
            translate("item_deleted_successfully").format(
                item_label=item_label.capitalize()
            )
        )


def clear_completed_items(
    file_path: Path,
    statuses: tuple[str, str],
    item_label: str,
) -> None:
    """Delete all completed items from a collection."""

    items = load_json_data(file_path)

    if not items:
        print(translate("no_items_found").format(item_label=item_label))
        return

    completed_items = [name for name, status in items.items() if status == statuses[1]]

    if not completed_items:
        print(translate("no_completed_items_found").format(item_label=item_label))
        return

    for name in completed_items:
        del items[name]

    if save_json_data(file_path, items):
        print(
            translate("completed_items_deleted").format(
                count=len(completed_items),
                item_label=item_label,
            )
        )
