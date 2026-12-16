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

def test_validate_employee_id():
    seen = set()
    assert validate_employee_id("E001", seen) == True
    assert validate_employee_id("E002", seen) == True
    assert validate_employee_id("E001", seen) == False  # Duplicate ID


def test_validate_employee_name():
    assert validate_employee_name("John Doe") == True
    assert validate_employee_name("Jane Smith") == True
    assert validate_employee_name("") == False  # Empty name


def test_validate_employee_email():
    assert validate_employee_email("john.doe@example.com") == True
    assert validate_employee_email("jane.smith@example.com") == True
    assert validate_employee_email("invalid.email") == False  # Invalid email format


def test_validate_employee_age():
    assert validate_employee_age(30) == True
    assert validate_employee_age(17) == False  # Underage
    assert validate_employee_age(100) == False  # Overage


def test_validate_employee_salary():
    assert validate_employee_salary(50000) == True
    assert validate_employee_salary(-1000) == False  # Negative salary
    assert validate_employee_salary(0) == False  # Zero salary

def test_validate_row():
    valid_row = ["E001", "John Doe", "john.doe@example.com", "30", "50000"]
    assert validate_row(valid_row) == True

    invalid_row = ["E001", "John Doe", "invalid.email", "30", "50000"]
    assert validate_row(invalid_row) == False
def test_processes_csv_file():
    # Assuming you have a sample CSV file for testing
    test_file_path = "data/employees.csv"
    processes_csv_file(test_file_path)
