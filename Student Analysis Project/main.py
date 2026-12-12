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

# Analyze student marks and grades - this function calculates the average marks, highest and lowest marks for a student

def analyze_student(student_name, marks_dict):
    total = sum(marks_dict.values())
    average = total / len(marks_dict)
    print(f"Average marks for {student_name}: {average}")

    max_subject = max(marks_dict, key=marks_dict.get)
    max_marks = marks_dict[max_subject]

    min_subject = min(marks_dict, key=marks_dict.get)
    min_marks = marks_dict[min_subject]

    print(max_subject + " has the highest marks of all: " + str(max_marks))
    print(min_subject + " has the lowest marks of all: " + str(min_marks))

# Student grade function - This function calculates the grade of a student based on their average marks

def student_grade(student_name, marks_dict):
    total = sum(marks_dict.values())
    average = total / len(marks_dict)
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


student_average = {}

# Generate report for each student

for student in students:
    
    marks = student["marks"]
    total_marks = sum(marks.values())
    average_marks = total_marks / len(marks)

    student_average[student['name']] = round(average_marks, 2)

    report = f"\n{student['name']} | Total : {total_marks} | Average : {round(average_marks, 2)} | Grade : {student_grade(student['name'], marks)}"
    
    print(report)
