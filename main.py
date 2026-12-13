
students = [
    {
        "name": "Rahul",
        "marks": {
            "maths": 85,
            "physics": 78,
            "computer_science": 92
        }
    },
    {
        "name": "Aman",
        "marks": {
            "maths": 65,
            "physics": 72,
            "computer_science": 80
        }
    }
]


# Calculate average marks

def calculate_average(marks_dict):
    total = sum(marks_dict.values())
    average = total / len(marks_dict)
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

for student in students:

    marks = student["marks"]

    total_marks = sum(marks.values())
    average_marks = calculate_average(marks)

    student_average[student["name"]] = round(average_marks, 2)

    report = (
        f"\n{student['name']} | "
        f"Total: {total_marks} | "
        f"Average: {round(average_marks, 2)} | "
        f"Grade: {student_grade(marks)}"
    )

    print(report)


print("\nStudent Average Dictionary:")
print(student_average)
    