import pytest
from unittest.mock import patch
from pathlib import Path
from src.validator import (
    validate_employee_id,
    validate_employee_name,
    validate_employee_email,
    validate_employee_age,
    validate_employee_salary,
    validate_row,
    processes_csv_file,
)

def test_validate_employee_age():
    assert validate_employee_age("25") == (True, None)
    assert validate_employee_age("17") == (False, "Age must be between 18 and 60")
    assert validate_employee_age("61") == (False, "Age must be between 18 and 60")
    assert validate_employee_age("-5") == (False, "Age must be between 18 and 60")
    assert validate_employee_age("abc") == (False, "Invalid age")
    assert validate_employee_age(None) == (False, "Invalid age")
def test_validate_employee_salary():
    assert validate_employee_salary("50000") == (True, None)
    assert validate_employee_salary("0") == (False, "Salary must be greater than zero")
    assert validate_employee_salary("-1000") == (False, "Salary must be greater than zero")
    assert validate_employee_salary("abc") == (False, "Invalid salary")
    assert validate_employee_salary(None) == (False, "Invalid salary")
def test_validate_employee_id():
    seen_ids = set()
    assert validate_employee_id("E001", seen_ids) == (True, None)
    seen_ids.add("E001")
    assert validate_employee_id("E001", seen_ids) == (False, "Duplicate employee ID")
def test_validate_employee_name():
    assert validate_employee_name("John Doe") == (True, None)
    assert validate_employee_name("") == (False, "Invalid employee name")
    assert validate_employee_name(None) == (False, "Invalid employee name")

def test_validate_employee_email():
    assert validate_employee_email("ravi@test.com") == (True, None)
    assert validate_employee_email("invalid-email") == (False, "Invalid employee email")
    assert validate_employee_email("") == (False, "Invalid employee email")
    assert validate_employee_email(None) == (False, "Invalid employee email")
def test_validate_row():
    seen_ids = set()
    row_valid = {
        "employee_id": "E001",
        "employee_name": "Ravi",
        "employee_email": "ravi@test.com",
        "employee_age": "26",
        "employee_salary": "45000"
    }
    #
    assert validate_row(row_valid, seen_ids) == (True, [])
def test_processes_csv_file(tmp_path):
    csv_content = """employee_id,employee_name,employee_email,employee_age,employee_salary
E001,Ravi,ravi@test.com,26,45000
E002,Priya,priya@test.com,28,55000
E003,Arun,invalid-email,25,40000
E004,Kiran,kiran@test.com,-5,35000
E005,Ravi,ravi2@test.com,30,60000
E006,Meena,meena@test.com,27,0
"""

    csv_file = tmp_path / "dummy.csv"
    csv_file.write_text(csv_content)

    valid_rows, invalid_rows = processes_csv_file(csv_file)

    assert len(valid_rows) == 3  # E001, E002, and E005 are valid
    assert len(invalid_rows) == 3  # E003, E004, and E006 are invalid

