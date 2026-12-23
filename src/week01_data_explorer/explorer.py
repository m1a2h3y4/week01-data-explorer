
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def explore_data(file_path):
    df = pd.read_csv(file_path)

    print("\n===== DATA EXPLORER =====")
    print("\nNumber of rows:", df.shape[0])
    print("Number of columns:", df.shape[1])

    print("\nColumn types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nSummary statistics:")
    print(df.describe(include="all"))

    # Create output directory
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    
    # Chart 1: Age distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x="Age", bins=10, kde=True)
    plt.title("Employee Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Number of Employees")
    plt.tight_layout()
    plt.savefig("outputs/age_distribution.png")
    plt.close()

    # Chart 2: Correlation heatmap
    plt.figure(figsize=(12, 8))
    numeric_df = df.select_dtypes(include="number")
    sns.heatmap(numeric_df.corr(), cmap="coolwarm")
    plt.title("Employee Data Correlation")
    plt.tight_layout()
    plt.savefig("outputs/correlation_heatmap.png")
    plt.close()

    # Chart 3: Average salary by department
    plt.figure(figsize=(8, 5))
    sns.barplot(data=df, x="Department", y="MonthlyIncome", errorbar=None)
    plt.title("Average Monthly Income by Department")
    plt.xlabel("Department")
    plt.ylabel("Average Monthly Income")
    plt.tight_layout()
    plt.savefig("outputs/salary_by_department.png")
    plt.close()

    print("\nThree charts saved successfully in the outputs folder!")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python explorer.py <csv_file>")
    else:
        explore_data(sys.argv[1])
