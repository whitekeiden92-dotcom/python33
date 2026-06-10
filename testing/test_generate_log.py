import os
from pathlib import Path

import pytest

from generate_log import generate_log


def test_generate_log_creates_timestamped_file(tmp_path):
    current = Path.cwd()
    try:
        os.chdir(tmp_path)
        filename = generate_log(["User logged in", "Settings saved"])
        output = tmp_path / filename

        assert output.exists()
        assert output.name.startswith("log_")
        assert output.name.endswith(".txt")
        assert output.read_text(encoding="utf-8").splitlines() == ["User logged in", "Settings saved"]
    finally:
        os.chdir(current)


def test_generate_log_empty_list_creates_empty_file(tmp_path):
    current = Path.cwd()
    try:
        os.chdir(tmp_path)
        filename = generate_log([])
        output = tmp_path / filename

        assert output.exists()
        assert output.read_text(encoding="utf-8") == ""
    finally:
        os.chdir(current)


def test_generate_log_invalid_input_raises_value_error():
    with pytest.raises(ValueError):
        generate_log("not a list")
