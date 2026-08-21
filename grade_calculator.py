def calculate_grade_and_message(marks):
    """Determines grade and encouraging message based on marks."""
    if marks >= 90:
        return "A", "Outstanding achievement! Keep reaching for the stars! 🌟"
    elif marks >= 80:
        return "B", "Very Good! Keep it up! 👍"
    elif marks >= 70:
        return "C", "Good effort! With a little more practice, you'll reach the top! 📈"
    elif marks >= 60:
        return "D", "Passed! Keep working hard to improve your score. 💪"
    else:
        return "F", "Don't be discouraged! Review the concepts and try again. 🚀"


def get_valid_marks():
    """Prompts for marks and handles validation using a while loop."""
    while True:
        try:
            raw_input = input("Enter marks (0-100): ").strip()
            marks = float(raw_input)

            if 0 <= marks <= 100:
                return marks
            else:
                print("⚠️ Invalid range! Marks must be between 0 and 100.\n")
        except ValueError:
            print("⚠️ Invalid input! Please enter a valid numerical value.\n")


def main():
    print("========================================")
    print("      STUDENT GRADE CALCULATOR          ")
    print("========================================")

    # Day 2: Student Input System
    student_name = input("Enter student name: ").strip()
    while not student_name:
        print("⚠️ Name cannot be blank.")
        student_name = input("Enter student name: ").strip()

    # Day 4: Input Validation with While Loop
    marks = get_valid_marks()

    # Day 3 & 5: Grading Logic & Final Formatting
    grade, message = calculate_grade_and_message(marks)

    print("\n" + "=" * 40)
    print(f"📊 RESULT FOR {student_name.upper()}:")
    print(f"Marks: {marks:g}/100")
    print(f"Grade: {grade}")
    print(f"Message: {message}")
    print("=" * 40)


if __name__ == "__main__":
    main()