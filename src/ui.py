"""Rich terminal UI components for the Polished CLI Todo application.

This module provides display and input functions using the Rich library
for beautiful, interactive terminal interfaces.
"""

from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm, IntPrompt, Prompt
from rich.table import Table

from models import Task

# Singleton console instance for consistent rendering
console = Console()


def welcome_banner() -> None:
    """Display welcome banner with app title and emoji.

    Example:
        >>> welcome_banner()
        ╭─────────────────────────────────────╮
        │  ✨ Polished CLI Todo - Phase I ✨  │
        ╰─────────────────────────────────────╯
    """
    banner = Panel(
        "[bold cyan]✨ Polished CLI Todo - Phase I ✨[/bold cyan]",
        border_style="bright_blue",
    )
    console.print(banner)


def menu() -> None:
    """Display main menu options.

    Example:
        >>> menu()
        [1] View all tasks
        [2] Add new task
        [3] Mark task complete
        [4] Update task
        [5] Delete task
        [6] Exit
    """
    console.print("\n[bold]Main Menu:[/bold]")
    console.print("  [1] View all tasks")
    console.print("  [2] Add new task")
    console.print("  [3] Mark task complete")
    console.print("  [4] Update task")
    console.print("  [5] Delete task")
    console.print("  [6] Exit")


def success(message: str) -> None:
    """Display success message in green.

    Args:
        message: Success message to display

    Example:
        >>> success("Task added successfully!")
        ✓ Task added successfully!
    """
    console.print(f"[green]✓ {message}[/green]")


def error(message: str) -> None:
    """Display error message in red.

    Args:
        message: Error message to display

    Example:
        >>> error("Task not found")
        ✗ Task not found
    """
    console.print(f"[red]✗ {message}[/red]")


def info(message: str) -> None:
    """Display informational message in blue.

    Args:
        message: Info message to display

    Example:
        >>> info("No tasks to display")
        ℹ No tasks to display
    """
    console.print(f"[blue]ℹ {message}[/blue]")


def display_task_table(tasks: list[Task]) -> None:
    """Display tasks in a formatted Rich table.

    Args:
        tasks: List of tasks to display

    Table columns:
        - ID: Task identifier
        - Title: Task title (cyan if pending, dim if completed)
        - Description: Task description
        - Status: ✓ (green) for completed, ○ (yellow) for pending
        - Created: Timestamp in YYYY-MM-DD HH:MM format

    Example:
        >>> from datetime import datetime
        >>> task1 = Task(1, "Buy milk", "2% milk", False, datetime.now())
        >>> task2 = Task(2, "Write code", "Finish UI", True, datetime.now())
        >>> display_task_table([task1, task2])
        ┏━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━┓
        ┃ ID ┃ Title     ┃ Description ┃ Status ┃ Created         ┃
        ┡━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━┩
        │  1 │ Buy milk  │ 2% milk     │ ○      │ 2025-01-01 ...  │
        │  2 │ Write ... │ Finish UI   │ ✓      │ 2025-01-01 ...  │
        └────┴───────────┴─────────────┴────────┴─────────────────┘
    """
    if not tasks:
        info("No tasks to display.")
        return

    table = Table(
        title="[bold]📝 Your Tasks[/bold]",
        show_header=True,
        header_style="bold magenta",
        border_style="bright_blue",
    )

    # Define columns
    table.add_column("ID", justify="right", style="cyan", no_wrap=True)
    table.add_column("Title", style="cyan")
    table.add_column("Description", style="white")
    table.add_column("Status", justify="center")
    table.add_column("Created", style="dim")

    # Add rows
    for task in tasks:
        # Format status with emoji and color
        status = (
            "[green]✓[/green]"
            if task.completed
            else "[yellow]○[/yellow]"
        )

        # Dim completed tasks
        title_style = "dim" if task.completed else "cyan"
        title = f"[{title_style}]{task.title}[/{title_style}]"

        # Format timestamp
        created = task.created_at.strftime("%Y-%m-%d %H:%M")

        table.add_row(
            str(task.id),
            title,
            task.description,
            status,
            created,
        )

    console.print(table)


def prompt_for_title(default: Optional[str] = None) -> str:
    """Prompt user for task title.

    Args:
        default: Optional default value for update operations

    Returns:
        User-entered title (may be empty)

    Example:
        >>> title = prompt_for_title()
        Task title: Buy groceries
        >>> title
        'Buy groceries'
        >>> # With default
        >>> title = prompt_for_title("Old title")
        Task title [Old title]: New title
        >>> title
        'New title'
    """
    if default:
        return Prompt.ask(
            "[cyan]Task title[/cyan]",
            default=default,
        )
    return Prompt.ask("[cyan]Task title[/cyan]")


def prompt_for_description(default: Optional[str] = None) -> str:
    """Prompt user for task description.

    Args:
        default: Optional default value for update operations

    Returns:
        User-entered description (may be empty)

    Example:
        >>> desc = prompt_for_description()
        Description (optional): Milk and eggs
        >>> desc
        'Milk and eggs'
        >>> # With default
        >>> desc = prompt_for_description("Old desc")
        Description (optional) [Old desc]: New desc
        >>> desc
        'New desc'
    """
    if default:
        return Prompt.ask(
            "[cyan]Description (optional)[/cyan]",
            default=default,
        )
    return Prompt.ask("[cyan]Description (optional)[/cyan]", default="")


def prompt_for_task_id() -> int:
    """Prompt user for task ID.

    Returns:
        User-entered task ID (positive integer)

    Validation:
        - Must be a valid integer
        - Rich IntPrompt handles validation automatically

    Example:
        >>> task_id = prompt_for_task_id()
        Task ID: 5
        >>> task_id
        5
        >>> # Invalid input re-prompts automatically
        >>> task_id = prompt_for_task_id()
        Task ID: abc
        Please enter a valid integer number
        Task ID: 5
    """
    return IntPrompt.ask("[cyan]Task ID[/cyan]")


def confirm_action(message: str) -> bool:
    """Prompt user for yes/no confirmation.

    Args:
        message: Confirmation question to ask

    Returns:
        True if user confirms (y/yes), False otherwise (n/no)

    Example:
        >>> confirmed = confirm_action("Delete this task?")
        Delete this task? (y/n): y
        >>> confirmed
        True
        >>> confirmed = confirm_action("Are you sure?")
        Are you sure? (y/n): n
        >>> confirmed
        False
    """
    return Confirm.ask(f"[yellow]{message}[/yellow]")
