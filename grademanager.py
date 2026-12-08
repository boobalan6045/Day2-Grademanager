
# STUDENT GRADE MANAGER

students = []


# 1. Calculate Grade
def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# 2. Add Student
def add_student():

    name = input("Enter student name: ").strip()

    if name == "":
        print("Name cannot be empty!")
        return

    try:
        mark = float(input("Enter mark (0-100): "))

        if mark < 0 or mark > 100:
            print("Mark must be between 0 and 100!")
            return

        student = {
            "name": name,
            "mark": mark,
            "grade": get_grade(mark)
        }

        students.append(student)

        print("Student added successfully!")

    except ValueError:
        print("Invalid mark! Enter numbers only.")


# 3. Show Results
def show_results():

    if not students:
        print("No student records available!")
        return

    print("\n---------------------------------------------")
    print(f"{'NAME':<20}{'MARK':<10}{'GRADE':<10}")
    print("---------------------------------------------")

    marks = []

    for student in students:

        print(
            f"{student['name']:<20}"
            f"{student['mark']:<10.1f}"
            f"{student['grade']:<10}"
        )

        marks.append(student["mark"])

    average = sum(marks) / len(marks)

    print("---------------------------------------------")
    print(f"Average: {average:.1f}")
    print(f"Highest: {max(marks):g}")
    print(f"Lowest: {min(marks):g}")
    print("---------------------------------------------")


# 4. Main Menu
def main():

    while True:

        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            show_results()

        elif choice == "3":
            print("Thank you! Program closed.")
            break

        else:
            print("Invalid choice! Try again.")


# Start Program
if __name__ == "__main__":
    main()
