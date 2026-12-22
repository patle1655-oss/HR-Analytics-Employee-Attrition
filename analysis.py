import pandas as pd 


df = pd.read_csv("data/WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Step 1: Dataset check
print(df.head())
print(df.info())
print(df.shape)
print(df.describe())
print(df.columns)

# Step 2: Missing Values Check
print(df.isnull().sum())
print("missing values:")

# Step 3: Duplicate Check
print("total duplicate rows:")
print(df.duplicated().sum())

# Step 4 – Employee Attrition Analysis
print("employee attrition count:")          # Company ke employees ka job chhodkar chale jaana ( Attrition) ka analysis karna hai
print(df['Attrition'].value_counts())

# Step 5 – Attrition Percentage
total_employees = len(df)                             # Count total employees
left_employees = (df["Attrition"] == "Yes").sum()     # Count employees who left the company

attrition_percentage = (left_employees / total_employees) * 100  # Calculate attrition percentage

print("Attrition Percentage:", round(attrition_percentage, 2), "%")   # Display attrition percentage

# Step 6 – Department-wise Attrition
department_attrition = df[df["Attrition"] == "Yes"].groupby("Department").size()

print("Department-wise Employee Attrition:")
print(department_attrition)                   # Har department mein kitne employees ne company chhodi ye pata karna

# Step 7 – Gender-wise Attrition
gender_attrition = df[df["Attrition"] == "Yes"].groupby("Gender").size()       # Count employees in each gender group

print("Gender-wise Employee Attrition:")
print(gender_attrition)

# Step 8 – Age-wise Attrition
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[17, 25, 35, 45, 60],                    # Define age groups for analysis 
    labels=["18-25", "26-35", "36-45", "46+"]
)

age_attrition = df[df["Attrition"] == "Yes"].groupby("AgeGroup", observed=False).size()      # Count employees in each age group who left the company

print("Age-wise Employee Attrition:")
print(age_attrition)                            # Har age group mein kitne employees ne company chhodi ye pata karna

# Step 9 – Job Role-wise Attrition
job_role_attrition = df[df["Attrition"] == "Yes"].groupby("JobRole").size()      # Count employees in each job role who left the company

jobrole_attrition = job_role_attrition.sort_values(ascending=False)       # Sort the job roles based on attrition count in descending order

print("Job Role-wise Employee Attrition:")
print(jobrole_attrition)

# Step 10 – Overtime vs Employee Attrition
overtime_attrition = df[df["Attrition"] == "Yes"].groupby("OverTime").size()      # Count employees who left the company based on overtime status

print("Overtime-wise Employee Attrition:")
print(overtime_attrition)

# Step 11 – First Chart: Employee Attrition Distribution

# Employee Attrition Distribution Chart

import matplotlib.pyplot as plt

# Count employees by attrition
attrition_count = df["Attrition"].value_counts()

# Create bar chart
plt.figure(figsize=(8, 5))

attrition_count.plot(kind="bar")

# Add chart title and labels
plt.title("Employee Attrition Distribution")
plt.xlabel("Employee Attrition")
plt.ylabel("Number of Employees")

# Show employee counts on bars
for i, value in enumerate(attrition_count):
    plt.text(i, value + 10, str(value), ha="center")

# Save chart
plt.savefig("charts/attrition_distribution.png", dpi=300, bbox_inches="tight")

# Display chart
plt.show()

# Step 12 – Department-wise Attrition Chart

# Select employees who left the company
department_attrition = df[df["Attrition"] == "Yes"].groupby("Department").size()

# Sort departments from highest to lowest
department_attrition = department_attrition.sort_values(ascending=False)

# Create bar chart
plt.figure(figsize=(9, 5))

department_attrition.plot(kind="bar")

# Add title and labels
plt.title("Department-wise Employee Attrition")
plt.xlabel("Department")
plt.ylabel("Number of Employees")

# Display values on bars
for i, value in enumerate(department_attrition):
    plt.text(i, value + 3, str(value), ha="center")

# Save chart
plt.savefig("charts/department_attrition.png", dpi=300, bbox_inches="tight")

# Display chart
plt.show()

# Step 13: Age Group-wise Attrition Chart

# Count employees who left in each age group
age_attrition = df[df["Attrition"] == "Yes"].groupby("AgeGroup", observed=False).size()

# Create bar chart
plt.figure(figsize=(8, 5))

age_attrition.plot(kind="bar")

# Add title and labels
plt.title("Age Group-wise Employee Attrition")
plt.xlabel("Age Group")
plt.ylabel("Number of Employees")

# Display values on bars
for i, value in enumerate(age_attrition):
    plt.text(i, value + 3, str(value), ha="center")

# Save chart
plt.savefig("charts/age_group_attrition.png", dpi=300, bbox_inches="tight")

# Display chart
plt.show()

# Step 14: Job Role-wise Attrition Chart

# Count employees who left in each job role
job_role_attrition = df[df["Attrition"] == "Yes"].groupby("JobRole").size()

# Sort from highest to lowest
job_role_attrition = job_role_attrition.sort_values(ascending=False)

# Create bar chart
plt.figure(figsize=(12, 6))

job_role_attrition.plot(kind="bar")

# Add title and labels
plt.title("Job Role-wise Employee Attrition")
plt.xlabel("Job Role")
plt.ylabel("Number of Employees")

# Display values on bars
for i, value in enumerate(job_role_attrition):
    plt.text(i, value + 2, str(value), ha="center")

# Save chart
plt.savefig("charts/job_role_attrition.png", dpi=300, bbox_inches="tight")

# Display chart
plt.show()
