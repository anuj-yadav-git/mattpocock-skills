"""Style guardrail: Python source lines must not exceed 100 characters."""

from pathlib import Path

MAX_LINE_LENGTH = 100


def test_python_source_lines_do_not_exceed_100_characters():
    project_root = Path(__file__).resolve().parents[1]
    python_files = list((project_root / "src").rglob("*.py")) + list(
        (project_root / "tests").rglob("*.py")
    )
    assert python_files, "expected Python source files under src/ and tests/"
    for path in python_files:
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            assert len(line) <= MAX_LINE_LENGTH, (
                f"{path}:{number} is {len(line)} characters (max {MAX_LINE_LENGTH})"
            )
