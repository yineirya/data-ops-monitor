import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from validate import validate

HEADER = "student_id,name,email,class,semester\n"


def write_csv(tmp_path, body):
    path = tmp_path / "test.csv"
    path.write_text(HEADER + body)
    return path


def test_clean_file_has_no_errors(tmp_path):
    path = write_csv(tmp_path,
        "1001,Ana Garcia,ana.garcia1@example.com,Python 101,Spring 2026\n"
        "1002,Luis Lopez,luis.lopez2@example.com,Web Design,Spring 2026\n")
    errors, clean_rows = validate(path)
    assert errors == []
    assert len(clean_rows) == 2


def test_missing_email_is_caught(tmp_path):
    path = write_csv(tmp_path, "1001,Ana Garcia,,Python 101,Spring 2026\n")
    errors, clean_rows = validate(path)
    assert len(errors) == 1
    assert "missing email" in errors[0]
    assert clean_rows == []


def test_invalid_email_is_caught(tmp_path):
    path = write_csv(tmp_path, "1001,Ana Garcia,ana.garciaexample.com,Python 101,Spring 2026\n")
    errors, _ = validate(path)
    assert "invalid email" in errors[0]


def test_duplicate_row_is_caught(tmp_path):
    row = "1001,Ana Garcia,ana.garcia1@example.com,Python 101,Spring 2026\n"
    path = write_csv(tmp_path, row + row)
    errors, clean_rows = validate(path)
    assert len(errors) == 1
    assert "duplicate row" in errors[0]
    assert len(clean_rows) == 1