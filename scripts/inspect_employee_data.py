from pathlib import Path

from rpa_challenge.readers.excel_reader import read_employee_data


project_root = Path(__file__).resolve().parents[1]

file_path = (
    project_root
    / "data"
    / "input"
    / "challenge.xlsx"
)

employees = read_employee_data(file_path)

print(f"\nTotal employees loaded: {len(employees)}")

for employee in employees:
    print(employee.model_dump())

print("\nPhone number data type:")
print(type(employees[0].phone_number))