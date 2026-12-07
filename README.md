# CLI-Todo

A lightweight interactive command-line to-do manager written in Python with SQLite persistence.

## Features

- Interactive CLI loop for managing tasks
- Local SQLite storage (`data.db`) created automatically on startup
- Create, list, update (name or description), and delete tasks
- Track task status (`in progress` / `Done`) with creation timestamps
- Zero external dependencies (uses Python's built-in `sqlite3` and `datetime` modules)

## Project Structure

- `main.py` — Interactive command loop (`-h`, `-q`, `add`, `update`, `delete`, `mark-done`, `mark-in-progress`, `list`)
- `db_control.py` — SQLite connection setup, `tasks` table initialization, and database operations
- `data.db` — SQLite database file generated automatically in the working directory when running the app

## Requirements

- Python 3.x

## Getting Started

1. Navigate to the project directory:
   ```bash
   cd CLI-Todo
   ```
2. Run the application:
   ```bash
   python main.py
   ```

## Usage

Once `main.py` is running, enter commands directly into the prompt:

| Command | Description |
| --- | --- |
| `-h` | Display all available commands |
| `add <task_name>` | Add a new task (prompts for `task description:`) |
| `update <task_id> name <new_task_name>` | Update the name of an existing task |
| `update <task_id> desc <new_task_description>` | Update the description of an existing task |
| `delete <task_id>` | Delete a task by ID |
| `mark-done <task_id>` | Mark a task as done |
| `mark-in-progress <task_id>` | Mark a task as in progress |
| `list` | List all tasks with ID, name, description, status, and creation date |
| `-q` | Quit the program and close the database connection |

### Example Session

```text
add Buy groceries
task description:Milk, eggs, and bread
Saving all of the values
****#####*******
list
ID: 1   Task Name:Buy groceries
Task Description:Milk, eggs, and bread      Status:in progress       Date created: 2026-12-07 15:15:00
mark-done 1
Marking done 1
-q
```

## Database Schema

`db_control.py` creates a `tasks` table in `data.db` if it does not already exist:

| Column | Type | Notes |
| --- | --- | --- |
| `id` | `INTEGER PRIMARY KEY` | Auto-incrementing task ID |
| `task_name` | `TEXT NOT NULL` | Name of the task |
| `task_description` | `TEXT NOT NULL` | Detailed task description |
| `status` | `INTEGER NOT NULL DEFAULT 0` | `0` = `in progress`, `1` = `Done` |
| `date_of_creation` | `TEXT` | Timestamp (`YYYY-MM-DD HH:MM:SS`) |
