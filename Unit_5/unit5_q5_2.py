# Name: Kasumi Thakur
# Roll Number: RU-25-10659
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student_{i:02d}" for i in range(1, 21)],
    "Python": [88, 76, 91, 65, 42, 82, 55, 95, 38, 73, 84, 69, 77, 90, 58, 81, 66, 93, 71, 86],
    "Maths":  [80, 72, 89, 70, 45, 78, 60, 92, 40, 75, 83, 68, 79, 88, 62, 85, 71, 94, 74, 82],
    "DBMS":   [85, 80, 94, 68, 50, 86, 57, 96, 35, 78, 88, 72, 81, 91, 60, 83, 69, 95, 76, 89],
    "DSA":    [90, 74, 87, 62, 48, 80, 53, 93, 42, 70, 86, 65, 75, 89, 56, 84, 68, 92, 73, 85],
    "English":[82, 78, 90, 75, 55, 84, 63, 91, 46, 79, 87, 70, 80, 94, 65, 86, 72, 93, 77, 88]
}

def grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"

def main():
    df = pd.DataFrame(data)
    subjects = ["Python", "Maths", "DBMS", "DSA", "English"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(grade)

    averages = df[subjects].mean()
    print("--- SUBJECT AVERAGES ---")
    print(averages.round(2))
    print("\n--- STUDENT RESULTS ---")
    print(df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))
    print("\nGrade distribution:")
    print(df["Grade"].value_counts().sort_index())

    # (a) Grouped/colored bar chart comparing subject averages.
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(averages.index, averages.values, label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_title("Average Marks by Subject")
    ax.set_ylabel("Average Marks")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig("subject_averages.png", dpi=300)
    plt.close(fig)

    # (b) Pie chart of grade distribution, with the largest slice exploded.
    counts = df["Grade"].value_counts().sort_index()
    largest_index = counts.values.argmax()
    explode = [0.1 if i == largest_index else 0 for i in range(len(counts))]
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%",
           explode=explode, startangle=90)
    ax.set_title("Student Grade Distribution")
    ax.legend(counts.index, title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig("grade_distribution.png", dpi=300)
    plt.close(fig)

    # (c) Histogram of overall percentages.
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Overall Percentage")
    ax.set_ylabel("Number of Students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig("percentage_histogram.png", dpi=300)
    plt.close(fig)

    df.to_csv("student_performance.csv", index=False)
    print("\nSaved three charts and student_performance.csv.")

if __name__ == "__main__":
    main()
