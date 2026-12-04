import numpy as np

# Part (c): Load the data

try:
    data = np.loadtxt('students.csv', delimiter=',', skiprows=1, dtype=int)
    print("Data loaded successfully!")
    print(data)

    # Part (d): Inspect the array

    print("\nPart (d): Inspect the array")

    print("Shape:", data.shape)
    print("Number of dimensions:", data.ndim)
    print("Size:", data.size)
    print("Data type:", data.dtype)

    # Store four mark columns
    marks = data[:, 1:5]

    print("Marks Array:")
    print(marks)

    # Part (e): Indexing and Slicing

    print("\nPart (e): Indexing and Slicing")

    print("10th student:", data[9])

    print("First 5 rows:")
    print(data[:5])

    print("Midterm and final marks of last 5 students:")
    print(data[-5:, 3:5])

    print("Final marks of every 4th student:")
    print(data[::4, 4])

    print("Rows 11 to 20 (Quiz and Midterm):")
    print(data[10:20, [1, 3]])

    # Part (f): Statistics

    print("\nPart (f): Statistics")

    print("Mean:", np.mean(marks, axis=0))
    print("Median:", np.median(marks, axis=0))
    print("Standard Deviation:", np.std(marks, axis=0))
    print("Highest marks:", np.max(marks, axis=0))
    print("Lowest marks:", np.min(marks, axis=0))

    labels = ["Quiz", "Assignment", "Midterm", "Final"]

    print("Mean per assessment:")

    for l, m in zip(labels, np.mean(marks, axis=0)):
        print(f"  {l}: {m:.2f}")

            # Part (g): Totals and results

    print("\nPart (g): Totals and results")

    weights = np.array([0.20, 0.10, 0.30, 0.40])  # quiz, assignment, midterm, final
    totals = np.dot(marks, weights)

    print("Totals of all students:")
    print(totals)

    print("Highest total:", np.max(totals))
    print("Lowest total:", np.min(totals))
    print("Average total:", np.mean(totals))

    # Number of students who passed (total >= 50)
    passed = np.sum(totals >= 50)
    print("Number of students who passed:", passed)

    # Topper's student_id
    topper_index = np.argmax(totals)
    topper_id = data[topper_index, 0]
    print("Topper's student_id:", topper_id)
 # Part (h): Reshape, stack and split
    print("\nPart (h): Reshape, stack and split")

    totals_column = totals.reshape(-1, 1)

    data_with_totals = np.hstack((data, totals_column))
    print("Data with totals column added:")
    print(data_with_totals)

    first_half, second_half = np.vsplit(data_with_totals, 2)

    print("First half average total:", np.mean(first_half[:, -1]))
    print("Second half average total:", np.mean(second_half[:, -1]))


except FileNotFoundError:
    print("Error: students.csv file not found!")