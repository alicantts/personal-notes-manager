import main as app
import pytest

def test_main_initializes_data_files(monkeypatch):
    initialized = {}

    def fake_initialize(*args):
        initialized["args"] = args
        return True

    inputs = iter(["2", "0"])

    monkeypatch.setattr(app, "initialize_data_files", fake_initialize)
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.main()

    assert initialized["args"] == (
        app.DATA_DIR,
        app.TASKS_FILE,
        app.SHOPPING_FILE,
        app.REMINDERS_FILE,
    )


def test_main_exits(monkeypatch, capsys):
    monkeypatch.setattr(
        app,
        "initialize_data_files",
        lambda *args: True,
    )

    inputs = iter(["2", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.main()

    assert "Thank you for using Personal Notes Manager!" in capsys.readouterr().out


def test_main_invalid_option(monkeypatch, capsys):
    inputs = iter(["2", "9", "0"])

    monkeypatch.setattr(
        app,
        "initialize_data_files",
        lambda *args: True,
    )
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.main()

    assert "Invalid option. Please try again." in capsys.readouterr().out


def test_main_runs_task_manager(monkeypatch):
    calls = []

    monkeypatch.setattr(
        app,
        "initialize_data_files",
        lambda *args: True,
    )
    monkeypatch.setattr(
        app,
        "run_task_manager",
        lambda: calls.append("tasks"),
    )

    inputs = iter(["2", "1", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.main()

    assert calls == ["tasks"]


def test_main_runs_shopping_manager(monkeypatch):
    calls = []

    monkeypatch.setattr(
        app,
        "initialize_data_files",
        lambda *args: True,
    )
    monkeypatch.setattr(
        app,
        "run_shopping_manager",
        lambda: calls.append("shopping"),
    )

    inputs = iter(["2", "2", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.main()

    assert calls == ["shopping"]


def test_main_runs_reminder_manager(monkeypatch):
    calls = []

    monkeypatch.setattr(
        app,
        "initialize_data_files",
        lambda *args: True,
    )
    monkeypatch.setattr(
        app,
        "run_reminder_manager",
        lambda: calls.append("reminders"),
    )

    inputs = iter(["2", "3", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.main()

    assert calls == ["reminders"]


def test_task_manager_menu(monkeypatch):
    calls = []

    functions = {
        "1": "show_tasks",
        "2": "add_task",
        "3": "toggle_task",
        "4": "delete_task",
        "5": "clear_completed_tasks",
    }

    for choice, function_name in functions.items():
        monkeypatch.setattr(
            app,
            function_name,
            lambda file_path, name=function_name: calls.append((name, file_path)),
        )

    inputs = iter(["1", "2", "3", "4", "5", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.run_task_manager()

    expected = [(function_name, app.TASKS_FILE) for function_name in functions.values()]

    assert calls == expected


def test_shopping_manager_menu(monkeypatch):
    calls = []

    functions = {
        "1": "show_shopping_items",
        "2": "add_shopping_item",
        "3": "toggle_shopping_item",
        "4": "delete_shopping_item",
        "5": "clear_purchased_items",
    }

    for choice, function_name in functions.items():
        monkeypatch.setattr(
            app,
            function_name,
            lambda file_path, name=function_name: calls.append((name, file_path)),
        )

    inputs = iter(["1", "2", "3", "4", "5", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.run_shopping_manager()

    expected = [
        (function_name, app.SHOPPING_FILE) for function_name in functions.values()
    ]

    assert calls == expected


def test_reminder_manager_menu(monkeypatch):
    calls = []

    functions = {
        "1": "show_reminders",
        "2": "add_reminder",
        "3": "delete_reminder",
    }

    for choice, function_name in functions.items():
        monkeypatch.setattr(
            app,
            function_name,
            lambda file_path, name=function_name: calls.append((name, file_path)),
        )

    inputs = iter(["1", "2", "3", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.run_reminder_manager()

    expected = [
        (function_name, app.REMINDERS_FILE) for function_name in functions.values()
    ]

    assert calls == expected


def test_task_manager_invalid_option(monkeypatch, capsys):
    inputs = iter(["9", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.run_task_manager()

    assert "Invalid option. Please try again." in capsys.readouterr().out


def test_shopping_manager_invalid_option(monkeypatch, capsys):
    inputs = iter(["9", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.run_shopping_manager()

    assert "Invalid option. Please try again." in capsys.readouterr().out


def test_reminder_manager_invalid_option(monkeypatch, capsys):
    inputs = iter(["9", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    app.run_reminder_manager()

    assert "Invalid option. Please try again." in capsys.readouterr().out


@pytest.mark.parametrize("exception", [KeyboardInterrupt, EOFError])
def test_run_application_handles_interruptions(monkeypatch, capsys, exception):
    def interrupted_main():
        raise exception

    monkeypatch.setattr(app, "main", interrupted_main)

    app.run_application()

    assert "Exiting the application safely." in capsys.readouterr().out