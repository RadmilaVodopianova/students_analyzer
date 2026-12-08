import pandas as pd

from data_processor import SUBJECTS


def analyze_subjects(data):
    """Calculate descriptive statistics for every subject."""
    statistics = {}

    for subject in SUBJECTS:
        scores = data[subject]
        modes = scores.mode().tolist()

        statistics[subject] = {
            "mean": scores.mean(),
            "median": scores.median(),
            "mode": ", ".join(str(value) for value in modes),
            "minimum": scores.min(),
            "maximum": scores.max(),
            "standard_deviation": scores.std(),
            "variance": scores.var(),
            "first_quartile": scores.quantile(0.25),
            "third_quartile": scores.quantile(0.75),
        }

    return pd.DataFrame(statistics).T


def save_students_report(data, output_path):
    """Create and save the summary report required by the assignment."""
    subject_averages = data[SUBJECTS].mean()
    best_student = data.loc[data["average_score"].idxmax()]

    report = pd.DataFrame(
        [
            ("Total students", len(data)),
            ("Number of groups", data["group"].nunique()),
            ("Overall average score", round(data["average_score"].mean(), 2)),
            ("Best subject", subject_averages.idxmax()),
            ("Most difficult subject", subject_averages.idxmin()),
            (
                "Best student",
                f'{best_student["name"]} ({best_student["average_score"]:.2f})',
            ),
            ("Average attendance", round(data["attendance"].mean(), 2)),
        ],
        columns=["Metric", "Value"],
    )

    report.to_csv(output_path, index=False)
    return report
