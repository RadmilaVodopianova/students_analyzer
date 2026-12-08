import pandas as pd


SUBJECTS = ["python", "sql", "html", "mathematics"]


def add_student_results(data):
    """Add average_score and performance columns."""
    result = data.copy()
    result["average_score"] = result[SUBJECTS].mean(axis=1)

    result["performance"] = pd.cut(
        result["average_score"],
        bins=[-float("inf"), 60, 75, 90, float("inf")],
        labels=["Poor", "Satisfactory", "Good", "Excellent"],
        right=False,
    )
    return result


def find_duplicates(data):
    """Return the number of duplicate rows."""
    return data.duplicated().sum()


def create_group_dataframes(data):
    """Create and return a dictionary with a DataFrame for each group."""
    return {
        group_name: group_data.copy()
        for group_name, group_data in data.groupby("group")
    }


def compare_groups(data):
    """Compare average scores and attendance across groups."""
    results = data.groupby("group").agg(
        students_count=("id", "count"),
        average_score=("average_score", "mean"),
        average_attendance=("attendance", "mean"),
    ).round(2)

    print("\nGroup comparison:")
    print(results)
    return results


def show_filtered_results(data):
    """Print the requested filtered and sorted student lists."""
    columns = ["name", "group", "age", "average_score", "attendance"]

    print("\nStudents with an average score above 85:")
    print(data.loc[data["average_score"] > 85, columns])

    low_subject_score = (data[SUBJECTS] < 60).any(axis=1)
    print("\nStudents with a score below 60 in at least one subject:")
    print(data.loc[low_subject_score, columns])

    print("\nStudents with attendance below 80:")
    print(data.loc[data["attendance"] < 80, columns])

    sorted_students = data.sort_values("average_score", ascending=False)
    print("\nStudents sorted by average score:")
    print(sorted_students[columns])

    print("\nThree students with the highest results:")
    print(sorted_students.head(3)[columns])

    age_and_score_filter = (
        data["age"].between(18, 20)
        & (data["average_score"] > 80)
    )
    print("\nStudents aged 18 to 20 with an average score above 80:")
    print(data.loc[age_and_score_filter, columns])