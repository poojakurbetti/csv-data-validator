import pandas as pd

# Load CSV
df = pd.read_csv("data/data.csv")

# List of errors
errors = []

# Rule 1: Email must not be empty
missing_email = df[df['email'].isnull()]
for _, row in missing_email.iterrows():
    errors.append({"id": row['id'], "error": "Missing email"})

# Rule 2: Age must be > 0
invalid_age = df[df['age'] <= 0]
for _, row in invalid_age.iterrows():
    errors.append({"id": row['id'], "error": f"Invalid age: {row['age']}"})

# Rule 3: Salary must be numeric
df['salary_check'] = pd.to_numeric(df['salary'], errors="coerce")
invalid_salary = df[df['salary_check'].isnull()]
for _, row in invalid_salary.iterrows():
    errors.append({"id": row['id'], "error": f"Invalid salary: {row['salary']}"})

# Save validation report
if errors:
    error_df = pd.DataFrame(errors)
    error_df.to_csv("validation_report.csv", index=False)
    print("Validation complete! Errors found. See validation_report.csv")
else:
    print("Validation complete! No errors found.")
