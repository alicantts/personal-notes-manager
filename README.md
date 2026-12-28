# Personal Notes Manager

A simple Python-based application for managing daily tasks, shopping lists, and reminders.

## Features

- **Task Management:** Add, list, complete, and delete tasks.
- **Shopping List:** Keep track of items you need to buy and items you have purchased.
- **Reminders:** Add, view, edit, and delete personal reminders.
- **Data Persistence:** Store information locally using JSON and text files.
- **Automatic Directory Creation:** Create the required data directory and files automatically.

## Technologies Used

- Python
- JSON
- pathlib
- File Handling

## Project Structure

```text
personal-notes-manager/
│
├── notlar.py
├── README.md
├── .gitignore
│
└── notlar/
    ├── yapilacaklar.txt
    ├── alisveris.txt
    └── hatirlatmalar.txt
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd personal-notes-manager
```

3. Run the application:

```bash
python notlar.py
```

## Data Storage

The application stores tasks and shopping items in JSON format and reminders in plain text files.

All data is stored locally on your computer.

## Future Improvements

- Add automated tests with pytest.
- Improve the user interface.
- Add data backup functionality.

## License

This project is currently not licensed for redistribution.
