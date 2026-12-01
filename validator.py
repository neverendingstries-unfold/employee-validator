import csv
from pathlib import Path
import re
import datetime
import sys

#BASE_DIR = Path(__file__).resolve().parent

file_path = Path("data") / "employees.csv"
# try:
#     with open(file_path, mode="r", newline="") as f:
#         reader = csv.DictReader(f)
#         print(reader.fieldnames)
#         row_count = 0
    
#         for row in reader:
#             print(row) 
#             row_count += 1
            
            
#         print(f"Total rows: {row_count}")
        
# except FileNotFoundError:
#     print(f"File not found: {file_path}")        
        
   #when i add new empty row no count increased it has no imapct 
   #when i added a clumn whith no comma it is adding to previus header and no creashing     {'employee_id': 'EMP006', 'email': 'test@company.com15-01-23', 'hire_date': None, 'salary': None, 'role': None, 'experience': None} 

def is_validate_email(email:str) -> bool:
    """Validate the email address format."""
    email_regex = r'^[a-z0-9._-]+@company\.com$'
    return re.fullmatch(email_regex, email, re.IGNORECASE) is not None
    
def is_valid_date(date_str: str) -> bool:
    """Validate the date format (DD-MM-YY)."""
    try:
        datetime.datetime.strptime(date_str, "%d-%m-%y")
        return True
    except ValueError:
        return False

def is_valid_salary(salary: str) -> bool:
    """Validate the salary format (numeric)."""
    try:
        salary_value = float(salary)
        return 118000 <= salary_value <= 120000000
    except ValueError:
        return False
def is_valid_experience(experience: str) -> bool:
    """Validate the experience format (numeric)."""
    try:
        experience_value = float(experience)
        return 0 <= experience_value <= 40
    except ValueError:
        return False    
def validate_row(row:dict, seen_ids:set) ->list[str]:
    """Validate a single row of employee data."""
    errors = []
    
    # Validate employee_id
    employee_id = row.get("employee_id")
    if not employee_id:
        errors.append("missing employee_id")
    elif employee_id in seen_ids:
        errors.append("duplicate employee_id")
    else:
        seen_ids.add(employee_id)
    #validate email
    email = row.get("email")
    if not email or not is_validate_email(email):
        errors.append("invalid email")
    #validate hire_date
    hire_date = row.get("hire_date")
    if not hire_date or not is_valid_date(hire_date):
        errors.append("invalid hire_date")
    #validate salary
    salary = row.get("salary")
    if not salary or not is_valid_salary(salary):
        errors.append("salary is not in range")
    #validate experience
    experience = row.get("experience")
    if not experience or not is_valid_experience(experience):
        errors.append("invalid experience")

    return errors

def process_file(file_path: str):

    seen_ids = set()
    valid_count = 0
    rejected_count = 0
    rejected_rows = []

    try:
        with open(file_path, mode="r", encoding="utf-8", newline="") as f:

            csv_reader = csv.DictReader(f)

            for row in csv_reader:

                line_number = csv_reader.line_num

                # Skip completely blank rows
                if not row or all(
                    value is None or not str(value).strip()
                    for value in row.values()
                ):
                    continue

                errors = validate_row(row, seen_ids)

                if not errors:
                    valid_count += 1

                else:
                    rejected_count += 1

                    employee_id = row.get("employee_id") or "<missing>"

                    rejected_rows.append({
                        "row_number": line_number,
                        "employee_id": employee_id,
                        "errors": errors
                    })

    except FileNotFoundError:
        print(f"File not found: {file_path}", file=sys.stderr)
        sys.exit(1)

    except UnicodeDecodeError:
        print(
            f"Unable to decode file using UTF-8: {file_path}",
            file=sys.stderr
        )
        sys.exit(1)

    # Print final report
    total_rows = valid_count + rejected_count

    print("\n========== VALIDATION REPORT ==========")
    print(f"{'Total rows':<20}: {total_rows}")
    print(f"{'Valid records':<20}: {valid_count}")
    print(f"{'Rejected records':<20}: {rejected_count}")

    print("\nRejected Records:")

    for record in rejected_rows:

        print(
            f"Row {record['row_number']:<5} | "
            f"{record['employee_id']:<10} | "
            f"{', '.join(record['errors'])}"
        )

    if not rejected_rows:
        print("No rejected records.")

    print("=======================================")

#    sys.exit(0)


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else "data/employees.csv"
    process_file(input_file)
