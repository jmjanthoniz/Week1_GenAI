"""Student Grade Manager - CLI program for storing marks and calculating grades."""


def get_grade(mark: float) -> str:
    """Convert a numeric mark (0-100) into a letter grade (A-E)."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def prompt_non_empty_name() -> str:
    """Prompt until a non-empty student name is entered."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name
        print("Name cannot be empty. Please enter a valid name.")


def prompt_valid_mark() -> float:
    """Prompt until a valid mark between 0 and 100 (inclusive) is entered."""
    while True:
        raw_mark = input("Enter mark (0-100): ").strip()
        if not raw_mark:
            print("Mark cannot be empty. Enter a number between 0 and 100.")
            continue
        try:
            mark = float(raw_mark)
        except ValueError:
            print(f"'{raw_mark}' is not a valid number. Please try again.")
            continue

        # Reject NaN or infinity
        if mark != mark or mark in (float("inf"), float("-inf")):
            print("Please enter a finite number between 0 and 100.")
            continue

        if 0 <= mark <= 100:
            # Store as int when a whole number is entered (e.g., 92 instead of 92.0)
            return int(mark) if mark.is_integer() else round(mark, 2)

        print("Mark must be between 0 and 100. Please try again.")


def add_student(students: list[dict]) -> None:
    """Collect a student's name and mark and append to the students list."""
    name = prompt_non_empty_name()
    mark = prompt_valid_mark()
    students.append({"name": name, "mark": mark})
    print(f"Added {name} with mark {mark} (Grade {get_grade(mark)}).")


def format_mark(mark: float) -> str:
    """Format a mark cleanly for display."""
    if isinstance(mark, float) and not mark.is_integer():
        return f"{mark:.1f}"
    return str(mark)


def show_results(students: list[dict]) -> None:
    """Print an aligned results table along with average, highest, and lowest marks."""
    if not students:
        print("No students recorded yet. Choose 'add' to enter student marks first.")
        return

    name_width = max(len("Name"), *(len(s["name"]) for s in students)) + 2
    mark_strings = [format_mark(s["mark"]) for s in students]
    mark_width = max(len("Mark"), *(len(m) for m in mark_strings)) + 2

    print()
    print(f"{'Name':<{name_width}}{'Mark':>{mark_width}}  Grade")
    print("-" * (name_width + mark_width + 7))

    for student, mark_str in zip(students, mark_strings):
        grade = get_grade(student["mark"])
        print(f"{student['name']:<{name_width}}{mark_str:>{mark_width}}  {grade}")

    marks = [s["mark"] for s in students]
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print()
    print(f"Average: {average:.1f}")
    print(f"Highest: {format_mark(highest)}    Lowest: {format_mark(lowest)}")
    print()


def main() -> None:
    """Run the main interactive menu loop."""
    students: list[dict] = []

    while True:
        print("\nMenu: [add] Add student | [show] Show results | [quit] Quit")
        choice = input("Choose an option: ").strip().lower()

        if choice in ("add", "a"):
            add_student(students)
        elif choice in ("show", "s"):
            show_results(students)
        elif choice in ("quit", "q", "exit"):
            print("Goodbye!")
            break
        else:
            print(f"Unknown option '{choice}'. Please enter 'add', 'show', or 'quit'.")


if __name__ == "__main__":
    main()