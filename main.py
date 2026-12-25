print  ("EduPro Instructor Performance Analysis")
print("Project Day 1 -setup successful")

import pandas as pd
import os

file_path = "data/EduPro_Dataset.xlsx"

output_folder = "data/cleaned"
os.makedirs(output_folder, exist_ok=True)

excel = pd.ExcelFile(file_path)

#Task 3: Data cleaning

for sheet in excel.sheet_names:
    print("\nProcessing:", sheet)

    df = pd.read_excel(file_path,sheet_name=sheet)

    df = df.dropna(how="all")
    df = df.dropna(axis=1,how="all")
    df = df.drop_duplicates()

    output_file = output_folder + "/" + sheet.lower() + "_cleaned.csv"

    df.to_csv(output_file, index=False)
    print("cleaned rows:", len(df))
    print("cleaned columns:",len(df.columns))
    print("Remaining duplicates:",df.duplicated().sum())
    print("saved:", output_file)

#Task 4: Missing value analysis

print("\nMissing value analysis")

for file in os.listdir(output_folder):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(output_folder,file))


        print("File:", file)

        print("\nMissing values:")
        print(df.isnull().sum())

        print("\nTotal missing values:")
        print(df.isnull().sum().sum())

        print("\nDataset shape:")
        print(df.shape)
print("\nAll tasks completed!")

# Task 5: Data type verification

print("\nData type verification")

for file in os.listdir(output_folder):
    if file.endswith(".csv"):

        df = pd.read_csv(os.path.join(output_folder, file))

        print("File:", file)
   
        print("\nColumn data types:")
        print(df.dtypes)
print("\nData type check completed!")

# Task 6  : User analysis

df = pd.read_csv("data/cleaned/users_cleaned.csv")

print("\n===== User analysis =====")

print("\nFirst 5 Users:")
print(df.head())

print("\nUser dataset information:")
print(df.info())

print("\nUser statistics:")
print(df.describe(include="all"))

print("\nUser analysis completed!")

# Task 7: Teacher performance analysis

df = pd.read_csv("data/cleaned/teachers_cleaned.csv")

print("\n===== Teacher performance analysis =====")

print("\nFirst 5 teachers:")
print(df.head())

print("\nTeacher dataset information:")

print("\nTeacher statistics:")
print(df.describe(include="all"))

print("\nAverage teacher rating:")
print(df.select_dtypes(include="number").mean())

print("\nTeacher performance analysis completed!")


# Task 8: Course quality analysis

df = pd.read_csv("data/cleaned/courses_cleaned.csv")

print("\n===== Course quality analysis =====")

print("\nFirst 5 courses:")
print(df.head())

print("\nCourse information:")
df.info()

print("\nCourse statistics:")
print(df.describe(include="all"))


print("\nCourse columns:")
print(df.columns.tolist())

print("\nCourse analysis completed!")


# Task 9: Transactions analysis

df = pd.read_csv("data/cleaned/transactions_cleaned.csv")

print("\n===== Transactions analysis =====")

print("\nFirst 5 transactions:")
print(df.head())

print("\nTransaction information:")
df.info()

print("\nTransaction statistics:")
print(df.describe(include="all"))

print("\nTotal transactions:")
print(len(df))

print("\nTransactions analysis completed!")

# Task 10: User visualization

import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/users_cleaned.csv")

print("\n===== User visualization =====")

print(df.columns.tolist())

column = df.select_dtypes(include="object").columns[0]

df[column].value_counts().head(10).plot(kind="bar")

plt.title("user distribution")
plt.xlabel(column)
plt.ylabel("number of users")

plt.tight_layout()

plt.savefig("visualizations/user_distribution.png")

plt.show()

print("user graph created successfully!")


# Task 11: Teacher performance visualization

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/cleaned/teachers_cleaned.csv")

print("\nTeacher columns:")
print(df.columns.tolist())

numeric_columns = df.select_dtypes(include="number").columns

print("\nNumeric columns:")
print(numeric_columns.tolist())

column = numeric_columns[-1]

df[column].dropna().plot(kind="hist",bins=10)

plt.xlabel(column)
plt.ylabel("number of teachers")

plt.tight_layout()

plt.savefig("visualizations/teachers_performance.png")

plt.show()

print("Teacher performance graph created successfully!")

# Task 12: Course visualization

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/courses_cleaned.csv")

print("\nCourse columns:")
print(df.columns.tolist())

column = df.select_dtypes(include="object").columns[0]

df[column].value_counts().head(10).plot(kind="bar")

plt.title("course distribution")
plt.xlabel(column)
plt.ylabel("number of courses")

plt.tight_layout()

plt.savefig("visualizations/courses_distribution.png")

plt.show()

print("course graph created successfully!")


# Task 13: Transaction visualization

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/transactions_cleaned.csv")

print("\nTransaction columns:")
print(df.columns.tolist())

numeric_columns = df.select_dtypes(include="number").columns

if len(numeric_columns) > 0:
    column = numeric_columns[0]

    df[column].dropna().plot(kind="hist",bins=10)
    plt.title("Transaction distribution")
    plt.xlabel(column)
    plt.ylabel("frequency")

    plt.tight_layout()
    plt.savefig("visualizations/transaction_distribution.png")
    plt.show()

    print("Transaction graph created successfully!")

else:
    print("No numeric column available for this graph.")


# Task 14: Transaction business insights

import pandas as pd

df = pd.read_csv("data/cleaned/transactions_cleaned.csv")

df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

print("\n===== Transaction business insights =====")

# Total transactions
print("\nTotal transactions:")
print(df["TransactionID"].nunique())

# Total revenue
print("\nTotal revenue:")
print(df["Amount"].sum())

# Average transaction amount
print("\nAverage transaction amount:")
print(df["Amount"].mean())

# Highest transaction amount
print("\nHighest transaction amount:")
print(df["Amount"].max())

#Lowest transaction amount
print("\nLowest transaction amount:")
print(df["Amount"].min())

# Payment method analysis
print("\nPayment Method distribution:")
print(df["PaymentMethod"].value_counts())

print("\nTransaction business analysis completed!")


# Task 15: Teacher-wise revenue analysis

import pandas as pd

transactions = pd.read_csv("data/cleaned/transactions_cleaned.csv")

teachers = pd.read_csv("data/cleaned/teachers_cleaned.csv")

transactions["Amount"] = pd.to_numeric(transactions["Amount"],errors="coerce")

teacher_revenue = transactions.groupby("TeacherID")["Amount"].sum().reset_index()
teacher_revenue = teacher_revenue.merge(teachers[["TeacherID", "TeacherName"]],on="TeacherID",how="left")

teacher_revenue = teacher_revenue.sort_values(by="Amount", ascending=False)

print("\n===== Teacher-wise revenue =====")
print(teacher_revenue)

print("\nHighest revenue teacher:")
print(teacher_revenue.iloc[0])

teacher_revenue.to_csv("reports/teacher_wise_revenue.csv",index=False)


# Task 16: Course-wise revenue analysis

import pandas as pd

transactions = pd.read_csv("data/cleaned/transactions_cleaned.csv")

courses = pd.read_csv("data/cleaned/courses_cleaned.csv")

transactions["Amount"] = pd.to_numeric(transactions["Amount"],errors="coerce")

course_analysis = transactions.groupby("CourseID").agg(Total_Revenue=("Amount", "sum"),Total_transactions=("TransactionID", "nunique"), Average_Amount=("Amount", "mean")).reset_index()

course_analysis = course_analysis.merge(courses[["CourseID", "CourseName"]],on="CourseID",how="left")

course_analysis = course_analysis.sort_values(by="Total_Revenue", ascending=False)

print("\n===== Course-wise revenue analysis =====")
print(course_analysis)

print("\nHighest revenue course:")
print(course_analysis.iloc[0])

course_analysis.to_csv("reports/course_wise_revenue.csv",index=False)

print("\nCourse revenue analysis completed!")


print("\nTeacher revenue analysis completed!")


# Task 17: Payment method revenue analysis

import pandas as pd

df = pd.read_csv("data/cleaned/transactions_cleaned.csv")

df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

payment_analysis = df.groupby("PaymentMethod").agg(Total_Revenue=("Amount", "sum"),Total_Transactions=("TransactionID", "nunique"),Average_Amount=("Amount", "mean")).reset_index()

payment_analysis = payment_analysis.sort_values(by="Total_Revenue", ascending=False)

print("\n===== Payment method analysis =====")
print(payment_analysis)

print("\nHighest revenue payment method:")

print(payment_analysis.iloc[0])

payment_analysis.to_csv("reports/payment_method_analysis.csv",index=False)

print("\nPayment method analysis completed!")


# Task 18: Monthly revenue trend analysis

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/transactions_cleaned.csv")


df["Amount"] = pd.to_numeric(df["Amount"],errors="coerce")

df["TransactionDate"] = pd.to_datetime(df["TransactionDate"],errors="coerce")

df = df.dropna(subset=["TransactionDate", "Amount"])

df["Month"] = df["TransactionDate"].dt.to_period("M").astype(str)

monthly_revenue = df.groupby("Month")["Amount"].sum().reset_index()

print("\n===== Monthly revenue =====")
print(monthly_revenue)

monthly_revenue.to_csv("reports/monthly_revenue.csv",index=False)

plt.figure(figsize=(10,5))

plt.plot(monthly_revenue["Month"],monthly_revenue["Amount"],marker="o")

plt.title("Monthly revenue trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/monthly_revenue_trend.png")

plt.show()

print("\nMonthly revenue analysis completed!")


# Task 19: User-wise spending analysis

import pandas as pd

transactions = pd.read_csv("data/cleaned/transactions_cleaned.csv")

users = pd.read_csv("data/cleaned/users_cleaned.csv")

transactions["Amount"] = pd.to_numeric(transactions["Amount"],errors="coerce")

user_analysis = transactions.groupby("UserID").agg(Total_Spending=("Amount", "sum"),Total_Transactions=("TransactionID","nunique"),Average_Spending=("Amount", "mean")).reset_index()

user_analysis = user_analysis.merge(users[["UserID", "UserName"]],on="UserID",how="left")

user_analysis = user_analysis.sort_values(by="Total_Spending",ascending=False)

print("\n===== User-wise spending analysis =====")
print(user_analysis)

print("\nHighest Spending User:")
print(user_analysis.iloc[0])

user_analysis.to_csv("reports/user_wise_spending.csv",index=False)

print("\nUser spending analysis completed!")


# Task 20: Teacher performance dashboard 

import pandas as pd
import matplotlib.pyplot as plt

teachers = pd.read_csv("data/cleaned/teachers_cleaned.csv")

transactions = pd.read_csv("data/cleaned/transactions_cleaned.csv")

transactions["Amount"] = pd.to_numeric(transactions["Amount"],errors="coerce")

teacher_analysis = transactions.groupby("TeacherID").agg(Total_Revenue=("Amount", "sum"),Total_Transactions=("TransactionID","nunique")).reset_index()

teacher_analysis = teacher_analysis.merge(teachers[["TeacherID", "TeacherName", "TeacherRating", "YearsOfExperience"]],on="TeacherID",how="left")

teacher_analysis = teacher_analysis.sort_values(by="TeacherRating", ascending=False)

print("\n===== Teacher performance dashboard =====")
print(teacher_analysis)

teacher_analysis.to_csv("reports/teacher_performance_dashboard.csv",index=False)

plt.figure(figsize=(10,5))

plt.bar(teacher_analysis["TeacherName"],teacher_analysis["TeacherRating"])

plt.title("Teacher rating comparison")
plt.xlabel("Teacher Name")
plt.ylabel("Teacher Rating")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/teacher_rating_comparison.png")

plt.show()

print("\nTeacher performance dashboard created!")


# Task 21: Course quality analysis

import pandas as pd
import matplotlib.pyplot as plt

courses = pd.read_csv("data/cleaned/courses_cleaned.csv")

print("\n===== Course quality analysis =====")

print("\nCourse category distribution:")
print(courses["CourseCategory"].value_counts())

print("\nCourse Type distribution:")
print(courses["CourseType"].value_counts())

print("\nCourse level distribution:")
print(courses["CourseLevel"].value_counts())

print("\nAverage course price:")
print(courses["CoursePrice"].mean())

print("\nAverage Course duration:")
print(courses["CourseDuration"].mean())

courses.to_csv("reports/course_quality_analysis.csv",index=False)

plt.figure(figsize=(9,5))

courses["CourseCategory"].value_counts().plot(kind="bar")

plt.title("Course category distribution")
plt.xlabel("course category")
plt.ylabel("Number of courses")

plt.tight_layout()

plt.savefig("visualizations/course_category_analysis.png")

plt.show()

print("\nCourse quality analysis completed!")


# Task 22: Chech ratting columns

import pandas as pd

courses = pd.read_csv("data/cleaned/courses_cleaned.csv")

teachers = pd.read_csv("data/cleaned/teachers_cleaned.csv")

print("\nAll course columns:")
print(courses.columns.tolist())

print("\nAll teacher columns:")
print(teachers.columns.tolist())


# Task 22: Course rating VS Teacher rating

import pandas as pd
import matplotlib.pyplot as plt

courses = pd.read_csv("data/cleaned/courses_cleaned.csv")

teachers = pd.read_csv("data/cleaned/teachers_cleaned.csv")

transactions = pd.read_csv("data/cleaned/transactions_cleaned.csv")

#convert ratings into numeric values

courses["CourseRating"] = pd.to_numeric(courses["CourseRating"],errors="coerce")

teachers["TeacherRating"] = pd.to_numeric(teachers["TeacherRating"],errors="coerce")

# Get unique teacher-course combinations

pairs = transactions[["CourseID", "TeacherID"]].drop_duplicates()

# Merge course and teacher ratings

analysis = pairs.merge(courses[["CourseID","CourseRating"]],on="CourseID",how="left")
analysis = analysis.merge(teachers[["TeacherID", "TeacherName", "TeacherRating"]],on="TeacherID",how="left")
analysis = analysis.dropna(subset=["CourseRating", "TeacherRating"])

print("\n===== Course and teacher rating analysis =====")
print(analysis)

print("\nAverage Course Rating:")
print(analysis["CourseRating"].mean())

print("\nAverage Teacher Rating:")
print(analysis["TeacherRating"].mean())

print("\nCorrelation:")
print(analysis["CourseRating"].corr(analysis["TeacherRating"]))

analysis.to_csv("reports/course_teacher_rating_analysis.csv",index=False)

plt.figure(figsize=(8,5))

plt.scatter(analysis["TeacherRating"],analysis["CourseRating"])

plt.title("Teacher Rating vs Course Rating")
plt.xlabel("Teacher Rating")
plt.ylabel("Course Rating")

plt.tight_layout()

plt.savefig("visualizations/course_teacher_rating.png")

plt.show()

print("\nRating analysis completed!")


# Task 23: Experience vs Teacher rating
 
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/teachers_cleaned.csv")

df["YearsOfExperience"] = pd.to_numeric(df["YearsOfExperience"], errors="coerce")

df["TeacherRating"] = pd.to_numeric(df["TeacherRating"], errors="coerce")

df = df.dropna(subset=["YearsOfExperience", "TeacherRating"])

print("\n===== Experience vs Teacher Rating =====")

print("\nAverage Experience:")
print(df["YearsOfExperience"].mean())

print("\nAverage Teacher Rating:")
print(df["TeacherRating"].mean())

print("\nCorrelation:")
print(df["YearsOfExperience"].corr(df["TeacherRating"]))

# Experience-wise rating comparison

experience_analysis = df.groupby("YearsOfExperience")["TeacherRating"].mean().reset_index()

print("\nExperience-wise Average Rating:")
print(experience_analysis)

experience_analysis.to_csv("reports/experience_rating_analysis.csv",index=False)

plt.figure(figsize=(9,5))

plt.scatter(df["YearsOfExperience"],df["TeacherRating"])

plt.title("Teacher Experience vs Teacher Rating")
plt.xlabel("Years of experience")
plt.ylabel("Teacher Rating")

plt.tight_layout()

plt.savefig("visualizations/experience_rating.png")

plt.show()

print("\nExperience analysis completed!")


# Task 24: Final business insights

import pandas as pd

transactions = pd.read_csv("data/cleaned/transactions_cleaned.csv")
teachers = pd.read_csv("data/cleaned/teachers_cleaned.csv")

courses = pd.read_csv("data/cleaned/courses_cleaned.csv")

users = pd.read_csv("data/cleaned/users_cleaned.csv")

transactions["Amount"] = pd.to_numeric(transactions["Amount"],errors="coerce")

teachers["TeacherRating"] = pd.to_numeric(teachers["TeacherRating"],errors="coerce")

courses["CourseRating"] = pd.to_numeric(courses["CourseRating"],errors="coerce")

print("\n===== EduPro Final buisness insights =====")

print("\n1. Total Revenue:")
print(transactions["Amount"].sum())

print("\n2. Total Transactions:")
print(transactions["TransactionID"].nunique())

print("\n3. Total Users:")
print(users["UserID"].nunique())

print("\n4. Total Teachers:")
print(teachers["TeacherID"].nunique())

print("\n5. Total Courses:")
print(courses["CourseID"].nunique())

print("\n6. Average teacher rating:")
print(teachers["TeacherRating"].mean())

print("\n7. Average course rating:")
print(courses["CourseRating"].mean())

print("\n8. Most popular paymentmethod:")
print(transactions["PaymentMethod"].mode().iloc[0])

# Save final summary

summary = pd.DataFrame({"Metric": ["Total Revenue", "Total Transactions", "Total Users", "Total Teachers", "Total Courses", "Average Teacher Rating", "Average Course Rating"],"value":[transactions["Amount"].sum(),
transactions["TransactionID"].nunique(),users["UserID"].nunique(),teachers["TeacherID"].nunique(),courses["CourseID"].nunique(),teachers["TeacherRating"].mean(),courses["CourseRating"].mean()]})
summary.to_csv("reports/final_business_summary.csv",index=False)

print("\nFinal buisness summary saved successfully!")







