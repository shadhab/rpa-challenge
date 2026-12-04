import pandas as pd

from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
file_path = project_root / "data" / "input" / "challenge.xlsx"

if not file_path.exists():
    raise FileNotFoundError(f"Excel file not found: {file_path}")

dataframe = pd.read_excel(file_path)

print("\nEXCEL COLUMNS:")
for column in dataframe.columns:
    print(f"- {column!r}")

print("\nTOTAL RECORDS:")
print(len(dataframe))

print("\nFIRST 3 RECORDS:")
print(dataframe.head(3).to_string(index=False))

print("\nDATA TYPES:")
print(dataframe.dtypes)