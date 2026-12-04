# DHA Suffa University
## Programming for Artificial Intelligence – Assignment 01

**Semester:** V – BS Computer Science  
**Campus:** DCK Campus  
**Teacher:** Vishal Kumar  
**Session:** Fall 2026  
**Due Date:** 06 December 2026

### Student Information

- **Student 1:** Fatima Khan
- **Student 1 ID:** [Enter your ID]
- **Student 2:** [Enter partner name]
- **Student 2 ID:** [Enter partner ID]

## Project Title
**Student Marks Analysis with a Virtual Environment and NumPy**

## Project Description

This assignment focuses on creating a Python virtual environment and analyzing the marks of 40 students using NumPy.

The dataset contains five columns:

- Student ID
- Quiz
- Assignment
- Midterm
- Final

## Part (a): Virtual Environment

### Commands

```bash
pip install uv
uv init pai-a1
cd pai-a1
uv venv
.venv\Scripts\activate
```

**Why is a virtual environment needed?**

1. It keeps project libraries separate from other Python projects.
2. It prevents package version conflicts and provides an isolated environment.

## Part (b): Install Libraries

The following libraries are used:

- NumPy
- Pandas
- Matplotlib

### Installation Commands

```bash
uv pip install numpy pandas matplotlib
uv pip freeze > requirements.txt
```

The `check_env.py` file displays library versions and the virtual environment location using `sys.prefix`.

## Part (c): Load the Data

The `students.csv` file is loaded using NumPy's `np.loadtxt()` function. The header row is skipped, and try-except handles file-not-found errors.

## Part (d): Inspect the Array

The program displays:
- Shape
- Number of dimensions
- Size
- Data type

The four assessment columns are stored in a separate marks array.

## Part (e): Indexing and Slicing

The program performs:
1. Complete row of the 10th student.
2. First five rows.
3. Midterm and final marks of the last five students.
4. Final marks of every fourth student.
5. Quiz and midterm marks of rows 11 to 20.

## Part (f): Statistics

NumPy is used to calculate:
- Mean
- Median
- Standard deviation
- Highest marks
- Lowest marks

## Part (g): Totals and Results

Weighted totals are calculated using `np.dot()`.

| Assessment | Weight |
|---|---:|
| Quiz | 20% |
| Assignment | 10% |
| Midterm | 30% |
| Final | 40% |

The program calculates the highest, lowest and average total, passed students and topper's student ID.

**Passing Criteria:** Total marks of 50 or above.

## Part (h): Reshape, Stack and Split

The program uses:
- `reshape()`
- `np.hstack()`
- `np.vsplit()`

The average totals of the first and second halves are compared.

## Part (i): GitHub Upload

The project is uploaded to GitHub using Git commands.

A `.gitignore` file is included to prevent uploading the `.venv` folder.

## Project Files

- `.gitignore`
- `README.md`
- `requirements.txt`
- `check_env.py`
- `students.csv`
- `analysis.py`

## How to Run

Activate the virtual environment and execute:

```bash
python analysis.py
```

To check the environment:

```bash
python check_env.py
```

## GitHub Repository

https://github.com/fatimakhan2025/pai-a1
