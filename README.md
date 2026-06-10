# Automating Python Projects with Pip, PyPi & Scripting

This lab includes a lightweight automation tool that:

- Uses pip-installed packages, including `requests` and `rich`.
- Writes modular Python scripts with command-line entry points.
- Tracks dependencies in `requirements.txt`.
- Generates timestamped output files for reproducibility.

## Files

- `generate_log.py`: writes a timestamped log file and demonstrates an API call using `requests`.
- `task_manager.py`: a command-line task manager that supports `add-task`, `complete-task`, and `list-tasks`.
- `requirements.txt`: lists pip dependencies for the project.
- `testing/test_generate_log.py`: tests the `generate_log` function.

## Setup

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

### Generate a log file

```bash
python generate_log.py
```

This script fetches a sample post from JSONPlaceholder and writes a timestamped log file called `log_YYYYMMDD.txt`.

### Manage tasks

Add a task:

```bash
python task_manager.py add-task "Write unit tests"
```

Complete a task:

```bash
python task_manager.py complete-task 1
```

List tasks:

```bash
python task_manager.py list-tasks
```

## Testing

Run tests with:

```bash
pytest
```
