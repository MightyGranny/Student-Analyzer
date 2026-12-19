""" The line number wise description of the code is as follows:
7. The data of all students is called from a file named students.json.
32. A function is created to calculate the average marks of a student.
42. A function is created to analyze the marks of a student and print the average, highest and lowest marks.
55. A function is created to calculate the grade of a student based on their average marks.
75. The final report of each student is printed, including their name, total marks, average marks, and grade.
105. The topper of the class is determined based on the highest average marks and printed.
117. The ranking of students based on their average marks is printed in descending order.
"""

import json

# Read student data from file
try:
    with open("students.json", "r") as file:
        students = json.load(file)
except FileNotFoundError:
    print("Error404: The file 'students.json' was not found.")
    students = []
except json.JSONDecodeError:
    print("Error: Invalid JSON format.")

    while True:
        continue_execution = input("Do you want to continue with an empty student list? (yes/no): ").strip().lower()
        if continue_execution == "yes":
            students = []
            break

        elif continue_execution == "no":
            students = []
            break

        else:
            print("Invalid input. Please enter yes or no.")


# Calculate average marks, with error handling for empty marks dictionary

def calculate_average(marks_dict):
    total = sum(marks_dict.values())
    if len(marks_dict) == 0:
        return None
    else:
        average = total/len(marks_dict)
    return average


# Analyze student marks

def analyze_student(student_name, marks_dict):
    average = calculate_average(marks_dict)

    max_subject = max(marks_dict, key=marks_dict.get)
    min_subject = min(marks_dict, key=marks_dict.get)

    print(f"Average marks for {student_name}: {average}")
    print(f"{max_subject} has the highest marks: {marks_dict[max_subject]}")
    print(f"{min_subject} has the lowest marks: {marks_dict[min_subject]}")


# Calculate student grade

def student_grade(marks_dict):
    average = calculate_average(marks_dict)

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "Needs Improvement"


# Store average marks

student_average = {}


# Generate report for each student
try:
    for student in students:

        marks = student["marks"]

        total_marks = sum(marks.values())
        average_marks = calculate_average(marks)
    
        student_average[student["name"]] = round(average_marks, 2)
        report = (
            f"{student['name']} | "
            f"Total: {total_marks} | "
            f"Average: {round(average_marks, 2)} | "
            f"Grade: {student_grade(marks)}"
        )
    
        print(report)
        analyze_student(student["name"], marks)

except KeyError as e:
    print(f"Error: Missing key {e} in student data.")

except TypeError as e:
    print(f"Error: Invalid data type in student data. {e}")

# Determine the class topper
if student_average:
    class_topper = max(student_average, key=student_average.get)
    topper_average = student_average[class_topper]
else:
    print("No student data is currently available.")


print(f"\nTopper: {class_topper} with average of {topper_average} Marks!" if student_average else "No topper yet.")
print("\nThe Ranking of Students is as follows:")

# Rank students based on average marks
ranked_students = sorted(student_average, key = student_average.get, reverse=True)

for rank, name in enumerate(ranked_students, start=1):
    print(f"{rank}. {name} - {student_average[name]:.2f}")