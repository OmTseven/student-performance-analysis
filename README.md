# 📊 Student Performance Data Handling and Analysis System

## 📖 Project Overview

This project performs data handling and analysis on student performance data. The system loads student records containing study hours, attendance, and marks, then performs data cleaning and basic statistical analysis.

## 🎯 Task Description

This project completes the following tasks as assigned:

### Task 1: Ingest (Load Data)
- Load `student_dataset_v2.csv` using pandas
- Display the first 10 rows of the dataset
- Display the last 5 rows of the dataset

### Task 2: Understand Data
- Print the shape of the dataset
- Print the column names
- Print the data types of all columns

### Task 3: Data Cleaning
- Check for missing values in the dataset
- Fill missing values in the **Marks** column using the **Average (Mean)** method

### Task 4: Basic Analysis
- Find the student with the **highest attendance**
- Calculate the **average study hours** of all students

## 📁 Project Structure

```
student-performance-analysis/
├── student_dataset_v2.csv    # The student performance dataset
├── student_analysis.py      # Main Python script for analysis
├── README.md                # Project documentation
└── requirements.txt         # Python dependencies
```

## 🛠️ Requirements

- Python 3.7+
- pandas
- numpy

## 📦 Installation

1. Clone or download this repository

2. Install the required dependencies:
```bash
pip install pandas numpy
```

## 🚀 How to Run

1. Navigate to the project directory:
```bash
cd student-performance-analysis
```

2. Run the analysis script:
```bash
python student_analysis.py
```

## 📊 Sample Output

```
======================================================================
TASK 1: DATA LOADING
======================================================================

📊 FIRST 10 ROWS OF THE DATASET:
--------------------------------------------------
     ID       Name  StudyHours  Attendance  Marks
0     1  Student_1         4.4          96   59.5
1     2  Student_2         9.6          61   60.0
...

======================================================================
TASK 2: DATA EXPLORATION
======================================================================

📐 SHAPE OF DATASET:
--------------------------------------------------
   • Number of rows: 1000
   • Number of columns: 5

======================================================================
TASK 3: DATA CLEANING
======================================================================

🔍 CHECKING FOR MISSING VALUES:
--------------------------------------------------
ID              0
Name            0
StudyHours      0
Attendance      0
Marks          21
dtype: int64

======================================================================
TASK 4: BASIC ANALYSIS
======================================================================

🎯 HIGHEST ATTENDANCE:
--------------------------------------------------
   • Student Name: Student_39
   • Attendance: 100%

⏰ AVERAGE STUDY HOURS:
--------------------------------------------------
   • Average Study Hours: 5.35 hours
```

## 📝 Dataset Information

The `student_dataset_v2.csv` contains 1000 student records with the following columns:

| Column | Description | Data Type |
|--------|-------------|-----------|
| ID | Unique Student Identifier | Integer |
| Name | Student's Name | String |
| StudyHours | Hours spent studying per day | Float |
| Attendance | Attendance percentage | Integer |
| Marks | Student's marks | Float |

## 🔍 Key Findings

- **Total Students**: 1000
- **Missing Values in Marks**: 21 (filled with mean)
- **Highest Attendance**: 100%
- **Average Study Hours**: ~5.35 hours

## 📚 Technologies Used

- **Python 3**: Programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing

## 👨‍🎓 Author

Student Performance Analysis Project

## 📄 License

This project is created for educational purposes.
