
students = [{"name": "Rahul",
        "marks": {
            "maths": 85,
            "physics": 78,
            "computer_science": 92
        }
    },{"name": "Aman",
        "marks": {
            "maths": 65,
            "physics": 72,
            "computer_science": 80}
    },{"name": "Sneha",
        "marks": {
            "maths": 90,
            "physics": 85,
            "computer_science": 95
        }
    },{"name": "Priya",
        "marks": {
            "maths": 75,
            "physics": 80,
            "computer_science": 88
        }
    },{"name": "Arjun",
        "marks": {
            "maths": 55,
            "physics": 60,
            "computer_science": 70
        }
    }]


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

    # print(f"Average marks for {student_name}: {average}")
    # print(f"{max_subject} has the highest marks: {marks_dict[max_subject]}")
    # print(f"{min_subject} has the lowest marks: {marks_dict[min_subject]}")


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
    
    class_topper = max(student_average, key=student_average.get)
    topper_average = student_average[class_topper]
    analyze_student(student["name"], marks)


print("\nStudent Average Dictionary:")
print(student_average)

print(f"\nTopper: {class_topper} with average of {topper_average} Marks!" if student_average else "No topper yet.")
print("\nThe Ranking of Students is as follows:")
# Rank students based on average marks
ranked_students = sorted(student_average, key = student_average.get, reverse=True)
for rank, name in enumerate(ranked_students, start=1):
    print(f"{rank}. {name} - {student_average[name]:.2f}")