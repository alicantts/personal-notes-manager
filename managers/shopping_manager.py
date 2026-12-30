
from config import SHOPPING_STATUSES
from localization import translate

from managers.collection_manager import (
    show_items,
    add_item,
    toggle_item,
    delete_item,
    clear_completed_items,
)


def show_shopping_items(file_path):
    show_items(
        file_path,
        SHOPPING_STATUSES,
        translate("shopping_item_label")
    )


def add_shopping_item(file_path):
    add_item(
        file_path,
        SHOPPING_STATUSES,
        translate("shopping_item_label")
    )


def toggle_shopping_item(file_path):
    toggle_item(
        file_path,
        SHOPPING_STATUSES,
        translate("shopping_item_label")
    )


def delete_shopping_item(file_path):
    delete_item(
        file_path,
        SHOPPING_STATUSES,
        translate("shopping_item_label")
    )


def clear_purchased_items(file_path):
    clear_completed_items(
        file_path,
        SHOPPING_STATUSES,
        translate("shopping_item_label")
    )
