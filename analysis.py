"""Employee Data Analysis using Python and Pandas."""
import pandas as pd

df = pd.read_csv("employees.csv")

print("First 5 rows:")
print(df.head(), "\n")

print("Dataset info:")
print("Rows, columns:", df.shape)
print("Missing values:\n", df.isnull().sum(), "\n")

print("Summary statistics:")
print(df[["age", "salary", "experience_years"]].describe(), "\n")

print("Average salary by department:")
print(df.groupby("department")["salary"].mean().round(2), "\n")

print("Employee count by city:")
print(df["city"].value_counts(), "\n")

print("Top 3 highest paid employees:")
print(df.nlargest(3, "salary")[["name", "department", "salary"]], "\n")

print("Correlation between experience and salary:",
      round(df["experience_years"].corr(df["salary"]), 2))

# Add a salary band column and save the result
df["salary_band"] = pd.cut(df["salary"], bins=[0, 50000, 80000, float("inf")],
                           labels=["Low", "Medium", "High"])
df.to_csv("employees_with_bands.csv", index=False)
print("\nSaved employees_with_bands.csv")
