# ✨ Polished CLI Todo - Phase I ✨

A beautiful, interactive command-line todo application built with Python and Rich terminal UI library.

## Features

- **5 CRUD Operations**: Add, View, Update, Mark Complete, Delete tasks
- **Rich Terminal UI**: Beautiful tables, colors, emojis, and panels
- **Interactive Menu**: Simple numbered menu for all operations
- **In-Memory Storage**: Fast, lightweight (data resets on exit)
- **Type-Safe**: Full Python 3.13+ type hints and PEP 8 compliance

## Screenshots

```
╭─────────────────────────────────────╮
│  ✨ Polished CLI Todo - Phase I ✨  │
╰─────────────────────────────────────╯

Main Menu:
  [1] View all tasks
  [2] Add new task
  [3] Mark task complete
  [4] Update task
  [5] Delete task
  [6] Exit
```

## Requirements

- **Python**: 3.13 or higher
- **Package Manager**: UV (recommended) or pip
- **Terminal**: Windows Terminal, iTerm2, Terminal.app, or any modern terminal with color support

## Installation

### Option 1: Using UV (Recommended)

```bash
# Install UV if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone or navigate to project directory
cd hackathon-todo-evolution

# Install dependencies
uv sync
```

### Option 2: Using pip

```bash
# Navigate to project directory
cd hackathon-todo-evolution

# Install dependencies
pip install -r requirements.txt
# OR install Rich directly
pip install rich>=13.7.0
```

## Usage

### Running the Application

```bash
# With UV
uv run python src/main.py

# With standard Python
python src/main.py
```

### Quick Start Guide

1. **View Tasks** - Select option `[1]` to see all tasks in a beautiful table
2. **Add Task** - Select option `[2]`, enter title and optional description
3. **Mark Complete** - Select option `[3]`, enter task ID to toggle completion
4. **Update Task** - Select option `[4]`, enter task ID and new values
5. **Delete Task** - Select option `[5]`, enter task ID and confirm deletion
6. **Exit** - Select option `[6]` to exit gracefully

### Example Workflow

```bash
$ python src/main.py

╭─────────────────────────────────────╮
│  ✨ Polished CLI Todo - Phase I ✨  │
╰─────────────────────────────────────╯

Main Menu:
  [1] View all tasks
  [2] Add new task
  [3] Mark task complete
  [4] Update task
  [5] Delete task
  [6] Exit

Choice: 2

➕ Add New Task
Task title: Buy groceries
Description (optional): Milk, eggs, bread
✓ Task added successfully! (ID: 1)

Choice: 1

📋 View All Tasks
┏━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━┓
┃ ID ┃ Title         ┃ Description     ┃ Status ┃ Created         ┃
┡━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━┩
│  1 │ Buy groceries │ Milk, eggs, ... │ ○      │ 2025-01-01 ...  │
└────┴───────────────┴─────────────────┴────────┴─────────────────┘

Choice: 3

✅ Mark Task Complete
Task ID: 1
✓ Task marked as completed!

Choice: 6
ℹ Goodbye! 👋
```

## Project Structure

```
hackathon-todo-evolution/
├── src/
│   ├── main.py         # Main entry point and menu loop
│   ├── models.py       # Task data model
│   ├── storage.py      # In-memory storage layer
│   ├── operations.py   # Business logic (CRUD operations)
│   └── ui.py          # Rich UI components
├── specs/              # Feature specifications
├── pyproject.toml     # Project configuration
├── .gitignore         # Git ignore patterns
└── README.md          # This file
```

## Architecture

The application follows a layered architecture:

1. **Domain Model** (`models.py`) - Task entity with validation
2. **Storage Layer** (`storage.py`) - In-memory list with ID generation
3. **Business Logic** (`operations.py`) - CRUD operations with validation
4. **Presentation Layer** (`ui.py`) - Rich terminal UI components
5. **Entry Point** (`main.py`) - Main menu loop and workflow orchestration

## Development

### Code Quality

All code follows:
- **PEP 8** style guidelines (79 character line length)
- **Type hints** for all function signatures
- **Docstrings** with examples for all public functions
- **Modular design** with clear separation of concerns

### Running Linters

```bash
# Format code
uv run ruff format src/

# Check linting
uv run ruff check src/

# Type checking
uv run mypy src/
```

## Limitations (Phase I)

- **No Persistence**: All tasks are stored in-memory and lost on exit
- **No Search/Filter**: View shows all tasks only
- **No Categories/Tags**: Tasks have title and description only
- **No Due Dates**: No scheduling or reminder features
- **No Multi-User**: Single-user, local-only application

These limitations are intentional for Phase I and will be addressed in future phases.

## Troubleshooting

### Rich not displaying colors

**Problem**: Terminal shows plain text without colors

**Solution**: Ensure you're using a modern terminal with color support:
- Windows: Use Windows Terminal (not CMD)
- macOS: Use iTerm2 or Terminal.app
- Linux: Use GNOME Terminal, Konsole, or similar

### Module not found errors

**Problem**: `ModuleNotFoundError: No module named 'rich'`

**Solution**: Install dependencies:
```bash
uv sync
# OR
pip install rich>=13.7.0
```

### Import errors between modules

**Problem**: `ModuleNotFoundError: No module named 'models'`

**Solution**: Run from project root directory:
```bash
# Make sure you're in: hackathon-todo-evolution/
python src/main.py
```

## License

MIT License - see project documentation for details.

## Credits

Built with:
- [Python 3.13+](https://www.python.org/)
- [Rich](https://github.com/Textualize/rich) - Beautiful terminal formatting
- [UV](https://github.com/astral-sh/uv) - Fast Python package manager

---

**Phase I - Polished CLI Edition** | Built for Hackathon Demo
