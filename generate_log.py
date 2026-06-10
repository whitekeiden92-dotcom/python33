from datetime import datetime
from pathlib import Path
from typing import List

import requests


def generate_log(log_entries: List[str]) -> str:
    """Write log entries to a timestamped file and return the filename."""
    if not isinstance(log_entries, list):
        raise ValueError("log_entries must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    path = Path(filename)

    with path.open("w", encoding="utf-8") as file:
        for entry in log_entries:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_latest_post() -> dict:
    """Fetch a sample post from JSONPlaceholder to demonstrate pip usage."""
    endpoint = "https://jsonplaceholder.typicode.com/posts/1"
    response = requests.get(endpoint, timeout=10)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    sample_post = fetch_latest_post()
    log_lines = [
        "Automation task starting",
        f"Fetched post title: {sample_post.get('title', 'No title')}",
        "Wrote task output to a timestamped log file",
    ]
    generate_log(log_lines)
