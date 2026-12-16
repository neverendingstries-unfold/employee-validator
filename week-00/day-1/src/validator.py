
import pathlib
import csv

file_path = (
    pathlib.Path(__file__).parent.parent.resolve()
    / "data"
    / "employees.csv"
)
#testing the merge conflitcs

def validate_employee_id(
    emp_id: str,
    seen_ids: set[str]
) -> tuple[bool, str | None]:

    if not emp_id or not emp_id.startswith("E") or not emp_id[1:].isdigit():
        return False, "Invalid employee ID"

    if emp_id in seen_ids:
        return False, "Duplicate employee ID"

    seen_ids.add(emp_id)
    return True, None


def validate_employee_name(employee_name):
    if not isinstance(employee_name, str) or not employee_name.strip():
        return False, "Invalid employee name"

    return True, None


def validate_employee_email(employee_email):
    if not isinstance(employee_email, str) or not employee_email.strip():
        return False, "Invalid employee email"

    if "@" not in employee_email:
        return False, "Invalid employee email"

    return True, None


def validate_employee_age(employee_age):
    try:
        age = int(employee_age)

        if not 18 <= age <= 60:
            return False, "Age validation failed: allowed range is 18-60"

        return True, None

    except (ValueError, TypeError):
        return False, "Invalid age"


def validate_employee_salary(employee_salary):
    try:
        salary = float(employee_salary)

        if salary <= 0:
            return False, "Salary must be greater than zero"

        return True, None

    except (ValueError, TypeError):
        return False, "Invalid salary"


def validate_row(row, seen_ids):
    errors = []

    emp_id = row["employee_id"]
    name = row["employee_name"]
    email = row["employee_email"]
    age = row["employee_age"]
    salary = row["employee_salary"]

    is_valid_id, id_error = validate_employee_id(emp_id, seen_ids)
    if not is_valid_id:
        errors.append(id_error)

    is_valid_name, name_error = validate_employee_name(name)
    if not is_valid_name:
        errors.append(name_error)

    is_valid_email, email_error = validate_employee_email(email)
    if not is_valid_email:
        errors.append(email_error)

    is_valid_age, age_error = validate_employee_age(age)
    if not is_valid_age:
        errors.append(age_error)

    is_valid_salary, salary_error = validate_employee_salary(salary)
    if not is_valid_salary:
        errors.append(salary_error)

    return len(errors) == 0, errors


def processes_csv_file(file_path):
    valid_rows = []
    invalid_rows = []
    seen_ids = set()

    if not file_path.exists():
        print(f"File not found: {file_path}")
        return valid_rows, invalid_rows

    try:
        with open(
            file_path,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            required_columns = {
                "employee_id",
                "employee_name",
                "employee_email",
                "employee_age",
                "employee_salary"
            }

            if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
                raise ValueError("CSV is missing required columns")

            for row in reader:
                is_valid, errors = validate_row(row, seen_ids)

                if is_valid:
                    valid_rows.append(row)
                else:
                    invalid_rows.append({
                        "record": row,
                        "errors": errors
                    })

    except (OSError, csv.Error, ValueError) as e:
        print(f"An error occurred: {e}")

    return valid_rows, invalid_rows


if __name__ == "__main__":
    valid_rows, invalid_rows = processes_csv_file(file_path)

    print("\nCSV processing completed.")
    print(f"Valid rows: {len(valid_rows)}")
    print(f"Invalid rows: {len(invalid_rows)}")

    print("\nValid Records:")
    for row in valid_rows:
        print(row)

    print("\nRejected Records:")
    for row in invalid_rows:
        print(row)
