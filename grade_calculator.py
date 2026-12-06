
def get_student_name():
    """Get a valid student name."""

    while True:
        name = input("Enter student name: ").strip()

        if name:
            return name

        print("Name cannot be empty. Try again.")


def get_marks(subject_number):
    """Accept marks between 0 and 100."""

    while True:
        value = input(
            f"Enter marks for Subject {subject_number}: "
        ).strip()

        try:
            marks = float(value)

            if 0 <= marks <= 100:
                return marks

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Invalid input. Enter a valid number.")


def calculate_grade(percentage):
    """Assign a grade based on percentage."""

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 40:
        return "E"
    else:
        return "F"


def display_result(name, marks):
    """Calculate and display the student's result."""

    total = sum(marks)
    percentage = total / 5
    grade = calculate_grade(percentage)

    print("\n================================")
    print("       STUDENT RESULT")
    print("================================")

    print(f"Student Name : {name}")

    for index, mark in enumerate(marks, start=1):
        print(f"Subject {index}: {mark:g}/100")

    print("--------------------------------")
    print(f"Total Marks  : {total:g}/500")
    print(f"Percentage   : {percentage:.2f}%")
    print(f"Final Grade  : {grade}")

    if grade == "F":
        print("Result       : FAIL")
    else:
        print("Result       : PASS")

    print("================================")


def main():
    print("\nSTUDENT GRADE CALCULATOR")
    print("-----------------------")

    name = get_student_name()

    marks = []

    for subject in range(1, 6):
        marks.append(get_marks(subject))

    display_result(name, marks)


if __name__ == "__main__":
    main()
