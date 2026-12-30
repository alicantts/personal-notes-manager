import json
from pathlib import Path

import pytest

from utils.file_handler import (
    load_json_data,
    save_json_data,
    load_text_list,
    save_text_list,
    initialize_data_files,
)

# ---------- load_json_data tests ----------


def test_load_json_data(tmp_path):
    file_path = tmp_path / "tasks.txt"
    test_data = {
        "Learn Python": "pending",
        "Practice Git": "completed",
    }

    file_path.write_text(json.dumps(test_data), encoding="utf-8")

    assert load_json_data(file_path) == test_data


def test_load_json_data_file_not_found(tmp_path):
    file_path = tmp_path / "missing.txt"

    assert load_json_data(file_path) == {}


def test_load_json_data_empty_file(tmp_path):
    file_path = tmp_path / "empty.txt"
    file_path.write_text("", encoding="utf-8")

    assert load_json_data(file_path) == {}


def test_load_json_data_invalid_json(tmp_path):
    file_path = tmp_path / "tasks.txt"
    invalid_content = '{"Learn Python": "pending"'

    file_path.write_text(invalid_content, encoding="utf-8")

    result = load_json_data(file_path)
    backup_path = file_path.with_suffix(".bak")

    assert result == {}
    assert backup_path.exists()
    assert backup_path.read_text(encoding="utf-8") == invalid_content
    assert not file_path.exists()


def test_load_json_data_existing_backup(tmp_path):
    file_path = tmp_path / "tasks.txt"
    backup_path = tmp_path / "tasks.bak"

    file_path.write_text("{invalid json", encoding="utf-8")
    backup_path.write_text("Previous backup", encoding="utf-8")

    result = load_json_data(file_path)
    second_backup = tmp_path / "tasks_1.bak"

    assert result == {}
    assert backup_path.read_text(encoding="utf-8") == "Previous backup"
    assert second_backup.exists()
    assert second_backup.read_text(encoding="utf-8") == "{invalid json"


def test_load_json_data_non_dictionary_json(tmp_path):
    file_path = tmp_path / "tasks.txt"

    file_path.write_text(
        json.dumps(["Python", "Git"]),
        encoding="utf-8",
    )

    result = load_json_data(file_path)

    assert result == {}
    assert file_path.with_suffix(".bak").exists()


@pytest.mark.parametrize(
    "data",
    [
        {"task": 123},
        {"task": True},
        {"task": None},
        {"task": ["pending"]},
    ],
)
def test_load_json_data_invalid_data_types(tmp_path, data):
    file_path = tmp_path / "tasks.txt"
    file_path.write_text(json.dumps(data), encoding="utf-8")

    result = load_json_data(file_path)

    assert result == {}
    assert file_path.with_suffix(".bak").exists()
    assert not file_path.exists()


# ---------- save_json_data tests ----------


def test_save_json_data(tmp_path):
    file_path = tmp_path / "tasks.txt"
    test_data = {
        "Learn Python": "pending",
        "Practice Git": "completed",
    }

    save_json_data(file_path, test_data)

    result = json.loads(file_path.read_text(encoding="utf-8"))

    assert result == test_data


def test_save_json_data_preserves_unicode(tmp_path):
    file_path = tmp_path / "tasks.txt"
    test_data = {"Türkçe": "öğrenildi"}

    save_json_data(file_path, test_data)

    content = file_path.read_text(encoding="utf-8")

    assert "Türkçe" in content
    assert "öğrenildi" in content


def test_save_json_data_error(tmp_path, monkeypatch, capsys):
    file_path = tmp_path / "tasks.txt"

    def mock_write_text(*args, **kwargs):
        raise OSError("Permission denied")

    monkeypatch.setattr(Path, "write_text", mock_write_text)

    save_json_data(file_path, {"Learn Python": "pending"})

    captured = capsys.readouterr()

    assert "Error saving tasks.txt" in captured.out


# ---------- load_text_list tests ----------


def test_load_text_list(tmp_path):
    file_path = tmp_path / "reminders.txt"

    file_path.write_text(
        "Study Python\nPractice Git\nReview project\n",
        encoding="utf-8",
    )

    assert load_text_list(file_path) == [
        "Study Python",
        "Practice Git",
        "Review project",
    ]


def test_load_text_list_file_not_found(tmp_path):
    file_path = tmp_path / "missing.txt"

    assert load_text_list(file_path) == []


def test_load_text_list_ignores_empty_lines(tmp_path):
    file_path = tmp_path / "reminders.txt"

    file_path.write_text(
        "Study Python\n\n   \nPractice Git\n",
        encoding="utf-8",
    )

    assert load_text_list(file_path) == [
        "Study Python",
        "Practice Git",
    ]


# ---------- save_text_list tests ----------


def test_save_text_list(tmp_path):
    file_path = tmp_path / "reminders.txt"
    reminders = [
        "Study Python",
        "Practice Git",
        "Review project",
    ]

    save_text_list(file_path, reminders)

    result = file_path.read_text(encoding="utf-8")

    assert result == "Study Python\nPractice Git\nReview project\n"


def test_save_text_list_empty_list(tmp_path):
    file_path = tmp_path / "reminders.txt"

    save_text_list(file_path, [])

    assert file_path.read_text(encoding="utf-8") == ""


def test_save_text_list_error(tmp_path, monkeypatch, capsys):
    file_path = tmp_path / "reminders.txt"

    def mock_write_text(*args, **kwargs):
        raise OSError("Permission denied")

    monkeypatch.setattr(Path, "write_text", mock_write_text)

    save_text_list(file_path, ["Study Python"])

    captured = capsys.readouterr()

    assert "Error saving reminders.txt" in captured.out


# ---------- initialize_data_files tests ----------


def test_initialize_data_files(tmp_path):
    data_dir = tmp_path / "data"

    tasks_file = data_dir / "tasks.txt"
    shopping_file = data_dir / "shopping.txt"
    reminders_file = data_dir / "reminders.txt"

    initialize_data_files(
        data_dir,
        tasks_file,
        shopping_file,
        reminders_file,
    )

    assert data_dir.exists()
    assert tasks_file.exists()
    assert shopping_file.exists()
    assert reminders_file.exists()

    assert load_json_data(tasks_file) == {}
    assert load_json_data(shopping_file) == {}
    assert load_text_list(reminders_file) == []


def test_initialize_data_files_preserves_existing_data(tmp_path):
    data_dir = tmp_path / "data"

    tasks_file = data_dir / "tasks.txt"
    shopping_file = data_dir / "shopping.txt"
    reminders_file = data_dir / "reminders.txt"

    data_dir.mkdir()

    tasks_file.write_text(
        '{"Learn Python": "completed"}',
        encoding="utf-8",
    )
    shopping_file.write_text(
        '{"Milk": "to_buy"}',
        encoding="utf-8",
    )
    reminders_file.write_text(
        "Study Python\n",
        encoding="utf-8",
    )

    initialize_data_files(
        data_dir,
        tasks_file,
        shopping_file,
        reminders_file,
    )

    assert load_json_data(tasks_file) == {"Learn Python": "completed"}
    assert load_json_data(shopping_file) == {"Milk": "to_buy"}
    assert load_text_list(reminders_file) == ["Study Python"]


def test_initialize_data_files_error(tmp_path, monkeypatch, capsys):
    data_dir = tmp_path / "data"

    tasks_file = data_dir / "tasks.txt"
    shopping_file = data_dir / "shopping.txt"
    reminders_file = data_dir / "reminders.txt"

    def mock_mkdir(*args, **kwargs):
        raise OSError("Permission denied")

    monkeypatch.setattr(Path, "mkdir", mock_mkdir)

    initialize_data_files(
        data_dir,
        tasks_file,
        shopping_file,
        reminders_file,
    )

    captured = capsys.readouterr()

    assert "Error initializing data files" in captured.out



def test_load_text_list_invalid_encoding_creates_backup(tmp_path):
    file_path = tmp_path / "reminders.txt"
    original_content = b"\xff\xfe\x80\x81"

    file_path.write_bytes(original_content)

    result = load_text_list(file_path)

    backup_path = file_path.with_suffix(".bak")

    assert result == []
    assert backup_path.exists()
    assert backup_path.read_bytes() == original_content
    assert not file_path.exists()

