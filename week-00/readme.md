# Employee Record Validator

## 1. Project Overview

The Employee Record Validator is a Python-based CSV validation application that reads employee records from a CSV file, validates employee information, and separates valid records from rejected records.

The application identifies invalid employee data and provides specific rejection reasons to make data correction easier.

## 2. Project Structure

day-1/
│
├── data/
│   └── employees.csv
│
├── src/
│   └── validator.py
│
├── tests/
│   └── test_validator.py
│
├── requirements.txt
└── README.md


## 3. Technologies Used

- Python 3.10+
- CSV module
- pathlib
- pytest

## 4. Validation Rules

The application validates the following employee fields:

| Field | Validation Rule |
|---|---|
| Employee ID | Must start with E followed by numeric characters |
| Employee Name | Must not be empty |
| Employee Email | Must contain @ |
| Employee Age | Must be between 18 and 60 |
| Employee Salary | Must be greater than zero |

### Duplicate Employee ID

The application uses a Python set to track previously processed employee IDs.

If an employee ID already exists, the record is rejected as a duplicate.

## 5. Application Workflow

1. Read the employee CSV file using `csv.DictReader`.
2. Extract individual employee records as dictionaries.
3. Validate each employee field.
4. Check for duplicate employee IDs.
5. Collect all validation errors for each rejected record.
6. Separate valid and invalid records.
7. Display processing results and rejection reasons.

## 6. Error Handling

The application handles:

- Missing CSV files.
- Missing required CSV columns.
- Invalid employee information.
- Duplicate employee IDs.
- CSV and file-processing errors.

Rejected records retain their original employee information along with the corresponding validation errors.

## 7. Installation and Setup

Clone the repository:


git clone <https://github.com/neverendingstries-unfold/employee-validator/tree/week0>
cd employee-validator/week-00/day-1


Create a virtual environment:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## 8. Run the Application

python src/validator.py

The application displays the valid and rejected employee records.

## 9. Run Unit Tests

Execute the test suite:

python -m pytest tests/test_validator.py -v

### Test Results

**Latest reported execution:**

- Total tests: 7
- Passed: 7
- Failed: 0

The tests cover employee ID, name, email, age, salary, row validation and CSV processing.

## 10. Python Concepts Practiced

This project helped practise:

- Functions and return values
- Type hints
- Lists, dictionaries and sets
- Tuple unpacking
- Exception handling
- File handling
- CSV processing with `DictReader`
- pathlib for file paths
- Unit testing with pytest
- Separating validation logic into reusable functions

## 11. Future Improvements

- Implement comprehensive email validation.
- Export valid records into a separate CSV file.
- Export rejected records with error descriptions.
- Add configurable validation rules.
- Add structured logging.

---

**Project:** Employee Record Validator  
**Learning Track:** AI Engineer to AI Architect — 66-Week Roadmap  
**Phase:** Week 0 — Baseline Diagnostic  
**Day:** 1