import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from code_gen import is_safe_code
from parser_runner import parse_log_lines

def test_code_safety_checkers():
    assert is_safe_code(r"^\[(?P<timestamp>[^\]]+)\]$") is True
    assert is_safe_code("import sys; sys.exit(1)") is False

def test_parse_log_lines():
    pattern = r"^\[(?P<timestamp>[^\]]+)\]\s+(?P<level>\w+):\s+(?P<message>.*)$"
    lines = [
        "[2026-07-25 12:00:00] INFO: Process started",
        "[2026-07-25 12:01:05] ERROR: System crashed"
    ]
    
    df = parse_log_lines(lines, pattern)
    
    assert len(df) == 2
    assert "timestamp" in df.columns
    assert df.at[0, "timestamp"] == "2026-07-25 12:00:00"
    assert df.at[1, "level"] == "ERROR"
    assert df.at[1, "message"] == "System crashed"
