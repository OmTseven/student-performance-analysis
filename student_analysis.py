"""
Student Performance Data Handling and Analysis System
=====================================================
This script performs data analysis on student performance data including:
- Data loading and exploration
- Data cleaning (handling missing values)
- Basic statistical analysis
"""

import pandas as pd
import numpy as np

# =============================================================================
# TASK 1: Ingest (Load Data)
# =============================================================================
print("=" * 70)
print("TASK 1: DATA LOADING")
print("=" * 70)

# Load the student dataset
df = pd.read_csv('student_dataset_v2.csv')

print("\n📊 FIRST 10 ROWS OF THE DATASET:")
print("-" * 50)
print(df.head(10).to_string())

print("\n📊 LAST 5 ROWS OF THE DATASET:")
print("-" * 50)
print(df.tail(5).to_string())

# =============================================================================
# TASK 2: Understand Data
# =============================================================================
print("\n" + "=" * 70)
print("TASK 2: DATA EXPLORATION")
print("=" * 70)

print("\n📐 SHAPE OF DATASET:")
print("-" * 50)
print(f"   • Number of rows: {df.shape[0]}")
print(f"   • Number of columns: {df.shape[1]}")

print("\n📋 COLUMN NAMES:")
print("-" * 50)
for i, col in enumerate(df.columns, 1):
    print(f"   {i}. {col}")

print("\n📝 DATA TYPES:")
print("-" * 50)
print(df.dtypes.to_string())

# =============================================================================
# TASK 3: Data Cleaning
# =============================================================================
print("\n" + "=" * 70)
print("TASK 3: DATA CLEANING")
print("=" * 70)

print("\n🔍 CHECKING FOR MISSING VALUES:")
print("-" * 50)
missing_values = df.isnull().sum()
total_missing = missing_values.sum()
print(missing_values.to_string())
print(f"\n   ➤ Total missing values: {total_missing}")

# Calculate the mean of Marks column (excluding NaN values)
marks_mean = df['Marks'].mean()
print(f"\n📊 MARKS STATISTICS:")
print("-" * 50)
print(f"   • Mean of Marks (before filling): {marks_mean:.2f}")
print(f"   • Number of missing Marks values: {df['Marks'].isnull().sum()}")

# Fill missing values in Marks column with the mean
df['Marks'] = df['Marks'].fillna(marks_mean)

print("\n✅ MISSING VALUES FILLED WITH MEAN:")
print("-" * 50)
print(f"   • All missing values in 'Marks' column filled with: {marks_mean:.2f}")
print(f"   • Remaining missing values: {df.isnull().sum().sum()}")

# =============================================================================
# TASK 4: Basic Analysis
# =============================================================================
print("\n" + "=" * 70)
print("TASK 4: BASIC ANALYSIS")
print("=" * 70)

print("\n🎯 HIGHEST ATTENDANCE:")
print("-" * 50)
highest_attendance_row = df.loc[df['Attendance'].idxmax()]
print(f"   • Student Name: {highest_attendance_row['Name']}")
print(f"   • Attendance: {highest_attendance_row['Attendance']}%")
print(f"   • Student ID: {highest_attendance_row['ID']}")

print("\n⏰ AVERAGE STUDY HOURS:")
print("-" * 50)
average_study_hours = df['StudyHours'].mean()
print(f"   • Average Study Hours: {average_study_hours:.2f} hours")

# Additional insights
print("\n📈 ADDITIONAL STATISTICS:")
print("-" * 50)
print(f"   • Average Marks: {df['Marks'].mean():.2f}")
print(f"   • Average Attendance: {df['Attendance'].mean():.2f}%")
print(f"   • Total Students: {len(df)}")

print("\n" + "=" * 70)
print("✅ ANALYSIS COMPLETE!")
print("=" * 70)
