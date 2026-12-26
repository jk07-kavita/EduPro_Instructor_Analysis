import streamlit as st
import pandas as pd

st.set_page_config(page_title="EduPro Analytics dashboard",page_icon=" ",layout="wide")

st.title("EduPro Analytic Dashboard")
st.markdown(""" ### Instructor performance and course quality evaluation
This project analysis educational business data to evaluate instructor performance, course quality, student transactions,and revenue generations.

**Technology used:** Python, Pandas, Matplotlib, Streamlit """)
st.divider()

# Load datasets

transactions = pd.read_csv("data/cleaned/transactions_cleaned.csv")

teachers = pd.read_csv("data/cleaned/teachers_cleaned.csv")

courses = pd.read_csv("data/cleaned/courses_cleaned.csv")

users = pd.read_csv("data/cleaned/users_cleaned.csv")

# Data preparation

transactions["Amount"] = pd.to_numeric(transactions["Amount"],errors="coerce")

teachers["TeacherRating"] = pd.to_numeric(teachers["TeacherRating"],errors="coerce")

courses["CourseRating"] = pd.to_numeric(courses["CourseRating"],errors="coerce")

# Sidebar

st.sidebar.title("Dashboard menu")

section = st.sidebar.selectbox("Choose Analysis",["Overview", "Teacher Performance", "Course Quality","Revenue Analysis"])

# KPI calculations

total_revenue = transactions["Amount"].sum()
total_transactions = transactions["TransactionID"].nunique()
total_users = users["UserID"].nunique()
total_courses = courses["CourseID"].nunique()

if section == "Overview":
    st.header("Business overview")

    col1,col2,col3,col4 = st.columns(4)
    col1.metric("Total Revenue", f"₹ {total_revenue:,.2f}")
    col2.metric("Transactions",total_transactions)
    col3.metric("Total Users",total_users)
    col4.metric("Total Courses",total_courses)

    st.subheader("Monthly Revenue Trend")
    transactions["TransactionDate"] = pd.to_datetime(transactions["TransactionDate"],errors="coerce")

    monthly = transactions.dropna(subset=["TransactionDate","Amount"]).copy()
    monthly["Month"] = (monthly["TransactionDate"].dt.to_period("M").astype(str))

    monthly_revenue = monthly.groupby("Month")["Amount"].sum()

    st.line_chart(monthly_revenue)
    st.subheader("Payment Method distribution")

    payment_data = transactions["PaymentMethod"].value_counts()

    st.bar_chart(payment_data)

elif section == "Teacher Performance":

    st.header("Teacher Performance analysis")

    st.metric("Average Teacher Rating",round(teachers["TeacherRating"].mean(),2))

    st.bar_chart(teachers.set_index("TeacherName")["TeacherRating"])
   
    st.dataframe(teachers,use_container_width=True)

elif section == "Course Quality":
    st.header("Course Quality Analysis")

    st.metric("Average Course Rating",round(courses["CourseRating"].mean(),2))

    st.bar_chart(courses.set_index("CourseName")["CourseRating"])

    st.subheader("Course Category distribution")

    st.bar_chart(courses["CourseCategory"].value_counts())

    st.dataframe(courses,use_container_width=True)

elif section == "Revenue Analysis":

    st.header("Revenue Analysis")

    teacher_revenue = transactions.groupby("TeacherID")["Amount"].sum().reset_index()

    teacher_revenue = teacher_revenue.merge(teachers[["TeacherID","TeacherName"]],on="TeacherID",how="left")

    st.subheader("Teacher-wise revenue")

    st.bar_chart(teacher_revenue.set_index("TeacherName")["Amount"])

    course_revenue = transactions.groupby("CourseID")["Amount"].sum().reset_index()

    course_revenue = course_revenue.merge(courses[["CourseID","CourseName"]],on="CourseID",how="left")

    st.subheader("Course-wise revenue")
    st.bar_chart(course_revenue.set_index("CourseName")["Amount"])

    st.sidebar.success("Dashboard is ready!")


     
