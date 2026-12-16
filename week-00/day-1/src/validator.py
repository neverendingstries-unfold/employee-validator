import pathlib

file_path = pathlib.Path(__file__).parent.parent.resolve()/"data" / "employees.csv"

def validate_employee_id(emp_id: str, seen_ids: set | None = None) -> bool:
    if not (emp_id.startswith("E") and emp_id[1:].isdigit()):
        return False
    
    if seen_ids is not None:
        if emp_id in seen_ids:
            return False
        seen_ids.add(emp_id)
        
    return True
def validate_employee_name(employee_name):
    if not employee_name or not isinstance(employee_name, str):
        return False
    return True
def validate_employee_email(employee_email):
    if not employee_email or "@" not in employee_email:
        return False
    return True
def validate_employee_age(employee_age):
    try:
        age = int(employee_age)
        if age < 18 or age > 65:
            return False
        return True
    except ValueError:
        return False 
def validate_employee_salary(employee_salary):
    try:
        salary = float(employee_salary)
        if salary < 200:
            return False
        return True
    except ValueError:
        return False

    
def validate_row(row):
    if len(row) != 5:
        return False
    employee_id, employee_name, employee_email, employee_age, employee_salary = row
    if not validate_employee_id(employee_id):
        return False
    if not validate_employee_name(employee_name):
        return False
    if not validate_employee_email(employee_email):
        return False
    if not validate_employee_age(employee_age):
            return False
    if not validate_employee_salary(employee_salary):
        return False
    
    return True

def processes_csv_file(file_path):
    with open(file_path, "r") as file:
        lines = file.readlines()
        for line in lines[1:]:  # Skip header
            row = line.strip().split(",")
            if not validate_row(row):
                print(f"Invalid row: {row}")

if __name__ == "__main__":
    processes_csv_file(file_path)
                