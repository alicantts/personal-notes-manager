from config import TASK_STATUSES
from managers.collection_manager import (
    show_items,
    add_item,
    toggle_item,
    delete_item,
    clear_completed_items,
)


def show_tasks(file_path):
    show_items(file_path, TASK_STATUSES, "task")


def add_task(file_path):
    add_item(file_path, TASK_STATUSES, "task")


def toggle_task(file_path):
    toggle_item(file_path, TASK_STATUSES, "task")


def delete_task(file_path):
    delete_item(file_path, TASK_STATUSES, "task")


def clear_completed_tasks(file_path):
    clear_completed_items(file_path, TASK_STATUSES, "task")
