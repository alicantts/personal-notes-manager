import json
from pathlib import Path


def _create_backup(file_path: Path) -> None:
    """Move an invalid file to a backup without overwriting existing backups."""

    backup_path = file_path.with_suffix(".bak")
    counter = 1

    while backup_path.exists():
        backup_path = file_path.with_name(f"{file_path.stem}_{counter}.bak")
        counter += 1

    try:
        file_path.replace(backup_path)
    except OSError:
        pass


def load_json_data(file_path: Path) -> dict:
    """Load valid dictionary data from a JSON file."""

    if not file_path.exists():
        return {}

    try:
        content = file_path.read_text(encoding="utf-8")

        if not content.strip():
            return {}

        data = json.loads(content)

        if not isinstance(data, dict):
            _create_backup(file_path)
            return {}

        if not all(isinstance(key, str) for key in data):
            _create_backup(file_path)
            return {}

        if not all(isinstance(value, str) for value in data.values()):
            _create_backup(file_path)
            return {}

        return data

    except (OSError, json.JSONDecodeError, UnicodeDecodeError):
        _create_backup(file_path)
        return {}


def save_json_data(file_path: Path, data: dict) -> bool:
    """Save dictionary data to a JSON file."""

    try:
        content = json.dumps(
            data,
            ensure_ascii=False,
            indent=2,
        )

        file_path.write_text(content, encoding="utf-8")
        return True

    except (OSError, TypeError, ValueError):
        print(f"Error saving {file_path.name}")
        return False



def load_text_list(file_path: Path) -> list[str]:
    """Load text lines from a file."""

    if not file_path.exists():
        return []

    try:
        content = file_path.read_text(encoding="utf-8")

        return [line.strip() for line in content.splitlines() if line.strip()]

    except UnicodeDecodeError:
        _create_backup(file_path)
        return []

    except OSError:
        return []



def save_text_list(file_path: Path, items: list[str]) -> bool:
    """Save a list of strings to a text file."""

    try:
        content = "\n".join(items)

        if content:
            content += "\n"

        file_path.write_text(content, encoding="utf-8")
        return True

    except (OSError, TypeError):
        print(f"Error saving {file_path.name}")
        return False


def initialize_data_files(
    data_dir: Path,
    tasks_file: Path,
    shopping_file: Path,
    reminders_file: Path,
) -> bool:
    """Create the data directory and files if they do not exist."""

    try:
        data_dir.mkdir(parents=True, exist_ok=True)

        for file_path in (tasks_file, shopping_file):
            if not file_path.exists():
                if not save_json_data(file_path, {}):
                    return False

        if not reminders_file.exists():
            reminders_file.write_text("", encoding="utf-8")

        return True

    except OSError as error:
        print(f"Error initializing data files: {error}")
        return False
