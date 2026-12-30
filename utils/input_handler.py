
from localization import translate


def get_menu_choice() -> str:
    """Get a menu choice from the user."""

    return input(translate("choose_option")).strip()


def get_item_index(item_count: int) -> int:
    """Get a valid item index from the user."""

    choice = input(translate("enter_item_number")).strip()

    if not choice.isdecimal():
        print(translate("invalid_number"))
        return -1

    index = int(choice) - 1

    if index < 0 or index >= item_count:
        print(translate("item_out_of_range"))
        return -1

    return index
