import json

from managers.collection_manager import (
    show_items,
    add_item,
    toggle_item,
    delete_item,
    clear_completed_items,
)

STATUSES = ("pending", "completed")


# ---------- show_items tests ----------


def test_show_items(capsys, tmp_path):
    file_path = tmp_path / "tasks.txt"

    data = {
        "Learn Python": "pending",
        "Practice Git": "completed",
    }

    file_path.write_text(json.dumps(data), encoding="utf-8")

    show_items(file_path, STATUSES, "task")

    output = capsys.readouterr().out

    assert "[ ] Learn Python - pending" in output
    assert "[X] Practice Git - completed" in output


def test_show_items_empty(capsys, tmp_path):
    file_path = tmp_path / "tasks.txt"
    file_path.write_text("{}", encoding="utf-8")

    show_items(file_path, STATUSES, "task")

    output = capsys.readouterr().out

    assert "No tasks found." in output


# ---------- add_item tests ----------


def test_add_item(monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.txt"
    file_path.write_text("{}", encoding="utf-8")

    monkeypatch.setattr("builtins.input", lambda _: "Learn Python")

    add_item(file_path, STATUSES, "task")

    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert result == {"Learn Python": "pending"}


def test_add_item_strips_whitespace(monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.txt"
    file_path.write_text("{}", encoding="utf-8")

    monkeypatch.setattr("builtins.input", lambda _: "  Learn Python  ")

    add_item(file_path, STATUSES, "task")

    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert result == {"Learn Python": "pending"}


def test_add_item_empty_name(capsys, monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.txt"
    file_path.write_text("{}", encoding="utf-8")

    monkeypatch.setattr("builtins.input", lambda _: "   ")

    add_item(file_path, STATUSES, "task")

    output = capsys.readouterr().out
    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert "Item cannot be empty." in output
    assert result == {}


def test_add_item_duplicate_name(capsys, monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.txt"

    file_path.write_text(
        json.dumps({"Learn Python": "pending"}),
        encoding="utf-8",
    )

    monkeypatch.setattr("builtins.input", lambda _: "learn python")

    add_item(file_path, STATUSES, "task")

    output = capsys.readouterr().out
    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert "This item already exists." in output
    assert result == {"Learn Python": "pending"}


# ---------- toggle_item tests ----------


def test_toggle_item_pending_to_completed(monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.txt"

    file_path.write_text(
        json.dumps({"Learn Python": "pending"}),
        encoding="utf-8",
    )

    monkeypatch.setattr("builtins.input", lambda _: "1")

    toggle_item(file_path, STATUSES, "task")

    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert result == {"Learn Python": "completed"}


def test_toggle_item_completed_to_pending(monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.txt"

    file_path.write_text(
        json.dumps({"Learn Python": "completed"}),
        encoding="utf-8",
    )

    monkeypatch.setattr("builtins.input", lambda _: "1")

    toggle_item(file_path, STATUSES, "task")

    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert result == {"Learn Python": "pending"}


def test_toggle_item_invalid_index(monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.txt"

    original_data = {"Learn Python": "pending"}

    file_path.write_text(
        json.dumps(original_data),
        encoding="utf-8",
    )

    monkeypatch.setattr("builtins.input", lambda _: "5")

    toggle_item(file_path, STATUSES, "task")

    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert result == original_data


def test_toggle_item_empty_collection(capsys, tmp_path):
    file_path = tmp_path / "tasks.txt"
    file_path.write_text("{}", encoding="utf-8")

    toggle_item(file_path, STATUSES, "task")

    output = capsys.readouterr().out

    assert "No tasks found." in output


# ---------- delete_item tests ----------


def test_delete_item(monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.txt"

    original_data = {
        "Learn Python": "pending",
        "Practice Git": "completed",
    }

    file_path.write_text(
        json.dumps(original_data),
        encoding="utf-8",
    )

    monkeypatch.setattr("builtins.input", lambda _: "1")

    delete_item(file_path, STATUSES, "task")

    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert result == {"Practice Git": "completed"}


def test_delete_item_invalid_index(monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.txt"

    original_data = {"Learn Python": "pending"}

    file_path.write_text(
        json.dumps(original_data),
        encoding="utf-8",
    )

    monkeypatch.setattr("builtins.input", lambda _: "5")

    delete_item(file_path, STATUSES, "task")

    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert result == original_data


def test_delete_item_empty_collection(capsys, tmp_path):
    file_path = tmp_path / "tasks.txt"
    file_path.write_text("{}", encoding="utf-8")

    delete_item(file_path, STATUSES, "task")

    output = capsys.readouterr().out

    assert "No tasks found." in output


# ---------- clear_completed_items tests ----------


def test_clear_completed_items(tmp_path):
    file_path = tmp_path / "tasks.txt"

    original_data = {
        "Learn Python": "pending",
        "Practice Git": "completed",
        "Review Project": "completed",
    }

    file_path.write_text(
        json.dumps(original_data),
        encoding="utf-8",
    )

    clear_completed_items(file_path, STATUSES, "task")

    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert result == {"Learn Python": "pending"}


def test_clear_completed_items_none_completed(capsys, tmp_path):
    file_path = tmp_path / "tasks.txt"

    original_data = {
        "Learn Python": "pending",
        "Practice Git": "pending",
    }

    file_path.write_text(
        json.dumps(original_data),
        encoding="utf-8",
    )

    clear_completed_items(file_path, STATUSES, "task")

    output = capsys.readouterr().out
    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert "No completed tasks found." in output
    assert result == original_data


def test_clear_completed_items_empty_collection(capsys, tmp_path):
    file_path = tmp_path / "tasks.txt"
    file_path.write_text("{}", encoding="utf-8")

    clear_completed_items(file_path, STATUSES, "task")

    output = capsys.readouterr().out

    assert "No tasks found." in output
