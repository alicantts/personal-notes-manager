from managers.task_manager import (
    show_tasks,
    add_task,
    toggle_task,
    delete_task,
    clear_completed_tasks,
)

from config import TASK_STATUSES


def test_show_tasks(monkeypatch, tmp_path):
    from managers import task_manager

    captured = {}

    def fake_show_items(file_path, statuses, item_label):
        captured["file_path"] = file_path
        captured["statuses"] = statuses
        captured["item_label"] = item_label

    monkeypatch.setattr(task_manager, "show_items", fake_show_items)

    file_path = tmp_path / "tasks.txt"
    show_tasks(file_path)

    assert captured["file_path"] == file_path
    assert captured["statuses"] == TASK_STATUSES
    assert captured["item_label"] == "task"


def test_add_task(monkeypatch, tmp_path):
    from managers import task_manager

    captured = {}

    def fake_add_item(file_path, statuses, item_label):
        captured["file_path"] = file_path
        captured["statuses"] = statuses
        captured["item_label"] = item_label

    monkeypatch.setattr(task_manager, "add_item", fake_add_item)

    file_path = tmp_path / "tasks.txt"
    add_task(file_path)

    assert captured["file_path"] == file_path
    assert captured["statuses"] == TASK_STATUSES
    assert captured["item_label"] == "task"


def test_toggle_task(monkeypatch, tmp_path):
    from managers import task_manager

    captured = {}

    def fake_toggle_item(file_path, statuses, item_label):
        captured["file_path"] = file_path
        captured["statuses"] = statuses
        captured["item_label"] = item_label

    monkeypatch.setattr(task_manager, "toggle_item", fake_toggle_item)

    file_path = tmp_path / "tasks.txt"
    toggle_task(file_path)

    assert captured["file_path"] == file_path
    assert captured["statuses"] == TASK_STATUSES
    assert captured["item_label"] == "task"


def test_delete_task(monkeypatch, tmp_path):
    from managers import task_manager

    captured = {}

    def fake_delete_item(file_path, statuses, item_label):
        captured["file_path"] = file_path
        captured["statuses"] = statuses
        captured["item_label"] = item_label

    monkeypatch.setattr(task_manager, "delete_item", fake_delete_item)

    file_path = tmp_path / "tasks.txt"
    delete_task(file_path)

    assert captured["file_path"] == file_path
    assert captured["statuses"] == TASK_STATUSES
    assert captured["item_label"] == "task"


def test_clear_completed_tasks(monkeypatch, tmp_path):
    from managers import task_manager

    captured = {}

    def fake_clear_completed_items(file_path, statuses, item_label):
        captured["file_path"] = file_path
        captured["statuses"] = statuses
        captured["item_label"] = item_label

    monkeypatch.setattr(
        task_manager,
        "clear_completed_items",
        fake_clear_completed_items,
    )

    file_path = tmp_path / "tasks.txt"
    clear_completed_tasks(file_path)

    assert captured["file_path"] == file_path
    assert captured["statuses"] == TASK_STATUSES
    assert captured["item_label"] == "task"
