# Test Valid Row: Pass a good dictionary to validate_row() and assert the result is [].

# Test Malformed Rows: Test missing fields, bad email, bad date, out-of-range salary, and duplicate IDs (you can write these as separate tests or use @pytest.mark.parametrize).

# Test File Processing: Use tmp_path to create a temporary CSV file with 1 valid row and 1 invalid row. Call process_file() on it and assert it completes (or use capsys to check the print output).

# Test Missing File: Pass a fake path to process_file() and assert that it calls sys.exit(1).

# Test Unexpected Exception: Use unittest.mock.patch to force csv.DictReader to raise an Exception (like RuntimeError). Your code should catch it (or exit cleanly) without printing personal data.
import pytest
from unittest.mock import patch
from pathlib import Path
from validator import process_file, validate_row


def test_validate_row():
    seen_ids = set()
    
    # Test case 1: Valid row
    row1 = {
        "employee_id": "EMP001",
        "email": "john.doe@company.com",
        "hire_date": "20-01-24",
        "salary": "200000",
        "experience": "5"
    }
    assert validate_row(row1, seen_ids) == []
@pytest.mark.parametrize(
    "field, value",
    [
        ("email", "invalid-email"),
        ("hire_date", "2020-13-01"),
        ("salary", "-1000"),
        ("employee_id", ""),
        ("experience", "-5"),
    ]
)    
def test_malformed_row(field, value):
    seen_ids = set()
    
    # Test case 2: Test missing fields, bad email, bad date, out-of-range salary, and duplicate IDs
    row = {
        "employee_id": "EMP002",
        "email": "jane.smith@company.com",
        "hire_date": "20-01-24",
        "salary": "200000",
        "experience": "5"
    }
    row[field] = value
    errors = validate_row(row, set())
    assert len(errors) > 0
    # Test File Processing: Use tmp_path to create a temporary CSV file with 1 valid row and 1 invalid row. Call process_file() on it and assert it completes (or use capsys to check the print output).
# 3. Test missing fields
def test_missing_field():

    row = {
        "employee_id": "EMP003",
        "email": "john.doe@company.com",
        "hire_date": "20-01-24",
        "salary": "200000"
    }

    errors = validate_row(row, set())

    assert len(errors) > 0


# 4. Test duplicate employee ID
def test_duplicate_id():

    seen_ids = {"EMP001"}

    row = {
        "employee_id": "EMP001",
        "email": "john.doe@company.com",
        "hire_date": "20-01-24",
        "salary": "200000",
        "experience": "5"
    }

    errors = validate_row(row, seen_ids)

    assert len(errors) > 0

def test_file_processing(tmp_path, capsys):
    # Create a temporary CSV file for testing
    csv_content = """employee_id,email,hire_date,salary,experience
EMP001,john.doe@company.com,20-01-24,200000,5
EMP002,jane.smith@x.com,20-02-24,-60000,10
"""
    csv_file = tmp_path / "test_employees.csv"
    csv_file.write_text(csv_content, encoding="utf-8")    
    
    # Call the process_file function
    process_file(str(csv_file))
    captured  = capsys.readouterr()
    assert "VALIDATION REPORT" in captured.out
    assert "Total rows          : 2" in captured.out
    assert "Valid records       : 1" in captured.out
    assert "Rejected records    : 1" in captured.out
    
    

def test_missing_file():
    # Test Missing File: Pass a fake path to process_file() and assert that it calls sys.exit(1).
    with pytest.raises(SystemExit) as exc_info:
        process_file("non_existent_file.csv")
    assert exc_info.value.code == 1
# Test Unexpected Exception: Use unittest.mock.patch to force csv.DictReader to raise an Exception (like RuntimeError). Your code should catch it (or exit cleanly) without printing personal data.
def test_unexpected_exception():
    with patch("csv.DictReader", side_effect=RuntimeError("Unexpected error")):
        with pytest.raises(SystemExit):
            process_file("dummy_file.csv")        
        
        