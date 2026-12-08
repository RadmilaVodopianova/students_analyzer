from pathlib import Path

from data_analyzer import analyze_subjects, save_students_report
from data_loader import load_students, show_data_overview
from data_processor import (
    add_student_results,
    compare_groups,
    create_group_dataframes,
    find_duplicates,
    show_filtered_results,
)


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "students.csv"
OUTPUT_DIR = BASE_DIR / "output"


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    students = load_students(DATA_FILE)
    show_data_overview(students)

    students = add_student_results(students)

    print("\nNumber of duplicate rows:")
    print(find_duplicates(students))

    group_dataframes = create_group_dataframes(students)
    print("\nStudent count in each group DataFrame:")
    for group_name, group_data in group_dataframes.items():
        print(f"Group {group_name}: {len(group_data)} students")

    compare_groups(students)

    show_filtered_results(students)

    print("\nStatistics for each subject:")
    print(analyze_subjects(students).round(2))

    report_path = OUTPUT_DIR / "students_report.csv"
    report = save_students_report(students, report_path)

    print("\nSummary report:")
    print(report.to_string(index=False))
    print(f"\nReport saved to: {report_path}")


if __name__ == "__main__":
    main()