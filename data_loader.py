import pandas as pd


def load_students(file_path):
    """Load the tab-separated students data from a file."""
    return pd.read_csv(file_path, sep="\t")


def show_data_overview(data):
    """Print basic information about the students table."""
    print("\nFirst five records:")
    print(data.head())

    print("\nLast five records:")
    print(data.tail())

    print("\nDataFrame shape:")
    print(data.shape)

    print("\nColumn types and non-empty values:")
    data.info()

    print("\nMissing values in each column:")
    print(data.isna().sum())

    print("\nNumber of students in each group:")
    print(data["group"].value_counts().sort_index())

    print("\nNumber of unique ages:")
    print(data["age"].nunique())
