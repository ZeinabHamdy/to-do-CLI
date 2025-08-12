# ET3 Internship Technical Assignment - Command-Line To-Do App

## Overview
This project is a technical assignment for the ET3 Software Development Internship.  
It is a command-line To-Do application written in Python that allows users to manage their daily tasks efficiently. The tasks are stored persistently in a JSON file.

---

## Option Chosen
**Option 2 – Command-Line To-Do App**

---

## Project Description
The application allows users to:
- Add new tasks with details such as name, description, priority, status, and category.
- List all tasks.
- Mark tasks as done.
- Delete tasks.
- Update existing tasks.
- Search tasks by category, name, or priority.
- Save all tasks persistently in a JSON file (`tasks.json`).

The app uses Object-Oriented Programming principles to separate task data (`Task` class) and task management logic (`TaskManager` class).

---

## How to Run
1. Clone this repository:
    ```bash
    git clone 'https://github.com/ZeinabHamdy/to-do-CLI'
    cd 'to-do-CLI'
    ```
2. Run the app:
    ```bash
    python todo.py
    ```
3. Follow the on-screen menu to interact with the To-Do app.

---

## Project Structure
- `task.py` — Defines the `Task` class representing a task.
- `task_manager.py` — Defines the `TaskManager` class handling task operations and data persistence.
- `todo.py` — Main CLI script that provides user interaction and calls `TaskManager`.
- `tasks.json` — JSON file storing all tasks.
- `requirements.txt` — Project dependencies.
- `.env` — Environment variables.
- `README.md` — Project documentation.

---

## Code Explanation and Function Usage

### `Task` class (in `task.py`)
Represents a single task.

- **`__init__(name, description, priority, status, category, id=0, created_at=None)`**  
  Initializes a new task with:  
  - `name` (str): Task name, must be non-empty.  
  - `description` (str): Task details.  
  - `priority` (str): One of `"low"`, `"medium"`, or `"high"`.  
  - `status` (str): Either `"pending"` or `"done"`.  
  - `category` (str): Task category.  
  - `id` (int): Unique identifier (assigned automatically).  
  - `created_at` (str): Timestamp, assigned automatically if not given.

- **`__str__()`**  
  Returns a formatted string representation of the task, shown when printed.

---

### `TaskManager` class (in `task_manager.py`)
Manages all tasks and handles persistence.

- **`__init__(file_path='tasks.json')`**  
  Loads tasks from the specified JSON file or initializes an empty list.

- **`get_next_id()`**  
  Calculates the next unique task ID.

- **`load_tasks()`**  
  Loads and parses tasks from the JSON file into `Task` objects.

- **`save_tasks()`**  
  Saves all current tasks into the JSON file in a readable format.

- **`add_task(task: Task)`**  
  Adds a new task with a unique ID, saves the updated list, and reloads tasks.

- **`delete_task(id: int)`**  
  Removes the task with the given ID and updates storage.

- **`list_tasks(curr=None, is_tasks=True)`**  
  Prints tasks: by default, all tasks; can also print filtered lists.

- **`mark_done(id: int)`**  
  Marks the task with the specified ID as `"done"` and saves.

- **`update_task(id: int, **kwargs)`**  
  Updates fields (name, description, priority, status, category) of a task by ID.

- **`search_by_category(value: str)`**  
  Lists all tasks matching a category.

- **`search_by_name(value: str)`**  
  Lists all tasks matching a name.

- **`search_by_priority(value: str)`**  
  Lists all tasks with a specific priority (`low`, `medium`, `high`).

---

### `todo.py` (Main Application)
Provides the user interface and interacts with `TaskManager`.

- Shows a menu with options:
  - Add task
  - List tasks
  - Delete task
  - Mark task as done
  - Update task
  - Search tasks (by category, name, priority)
  - Exit

- Accepts user input to perform operations via `TaskManager`.

---


## Technologies Used
- Python 3.x  
- JSON for persistent task storage  
- Object-Oriented Programming

---

## Notes
- Input validation ensures only allowed priorities and statuses are accepted.
- Tasks get automatically assigned unique IDs.
- The application gracefully handles missing or empty `tasks.json`.
- Easily extensible with more features like tags, timestamps, or network syncing.

---


