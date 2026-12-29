from managers.reminder_manager import (
    show_reminders,
    add_reminder,
    delete_reminder,
)

# ---------- show_reminders tests ----------


def test_show_reminders(capsys, tmp_path):
    file_path = tmp_path / "reminders.txt"

    file_path.write_text(
        "Study Python\nPractice Git\nReview project\n",
        encoding="utf-8",
    )

    show_reminders(file_path)

    output = capsys.readouterr().out

    assert "1. Study Python" in output
    assert "2. Practice Git" in output
    assert "3. Review project" in output


def test_show_reminders_empty(capsys, tmp_path):
    file_path = tmp_path / "reminders.txt"
    file_path.write_text("", encoding="utf-8")

    show_reminders(file_path)

    output = capsys.readouterr().out

    assert "No reminders found." in output


# ---------- add_reminder tests ----------


def test_add_reminder(monkeypatch, tmp_path):
    file_path = tmp_path / "reminders.txt"
    file_path.write_text("", encoding="utf-8")

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Study Python",
    )

    add_reminder(file_path)

    result = file_path.read_text(encoding="utf-8")

    assert result == "Study Python\n"


def test_add_reminder_strips_whitespace(monkeypatch, tmp_path):
    file_path = tmp_path / "reminders.txt"
    file_path.write_text("", encoding="utf-8")

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "  Study Python  ",
    )

    add_reminder(file_path)

    result = file_path.read_text(encoding="utf-8")

    assert result == "Study Python\n"


def test_add_reminder_empty(capsys, monkeypatch, tmp_path):
    file_path = tmp_path / "reminders.txt"
    file_path.write_text("", encoding="utf-8")

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "   ",
    )

    add_reminder(file_path)

    output = capsys.readouterr().out
    result = file_path.read_text(encoding="utf-8")

    assert "Reminder cannot be empty." in output
    assert result == ""


def test_add_reminder_preserves_existing_reminders(
    monkeypatch,
    tmp_path,
):
    file_path = tmp_path / "reminders.txt"

    file_path.write_text(
        "Practice Git\n",
        encoding="utf-8",
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Study Python",
    )

    add_reminder(file_path)

    result = file_path.read_text(encoding="utf-8")

    assert result == "Practice Git\nStudy Python\n"


# ---------- delete_reminder tests ----------


def test_delete_reminder(monkeypatch, tmp_path):
    file_path = tmp_path / "reminders.txt"

    file_path.write_text(
        "Study Python\nPractice Git\nReview project\n",
        encoding="utf-8",
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "2",
    )

    delete_reminder(file_path)

    result = file_path.read_text(encoding="utf-8")

    assert result == "Study Python\nReview project\n"


def test_delete_reminder_invalid_index(monkeypatch, tmp_path):
    file_path = tmp_path / "reminders.txt"

    original_content = "Study Python\nPractice Git\n"

    file_path.write_text(
        original_content,
        encoding="utf-8",
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "5",
    )

    delete_reminder(file_path)

    result = file_path.read_text(encoding="utf-8")

    assert result == original_content


def test_delete_reminder_empty(capsys, tmp_path):
    file_path = tmp_path / "reminders.txt"
    file_path.write_text("", encoding="utf-8")

    delete_reminder(file_path)

    output = capsys.readouterr().out

    assert "No reminders found." in output
