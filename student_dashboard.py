# Student Performance Visualization Dashboard
# Author: Akshada Dinde
# Week 4 Client Project

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    print("Student Performance Dashboard")
    print("--------------------------------")

    # Load dataset
    df = pd.read_csv("student_performance.csv")

    # Create total score column
    df["total_score"] = df["math_score"] + df["science_score"] + df["english_score"]

    # 1️⃣ Scatter Plot: Study Hours vs Total Score
    plt.figure()
    plt.scatter(df["study_hours"], df["total_score"])
    plt.xlabel("Study Hours")
    plt.ylabel("Total Score")
    plt.title("Study Hours vs Total Score")
    plt.show()

    # 2️⃣ Histogram: Math Score Distribution
    plt.figure()
    plt.hist(df["math_score"], bins=5)
    plt.xlabel("Math Score")
    plt.ylabel("Frequency")
    plt.title("Distribution of Math Scores")
    plt.show()

    # 3️⃣ Correlation Heatmap
    plt.figure()
    correlation = df.corr()
    sns.heatmap(correlation, annot=True)
    plt.title("Feature Correlation Heatmap")
    plt.show()

    # 4️⃣ Pairplot
    sns.pairplot(df)
    plt.show()


if __name__ == "__main__":
    main()
