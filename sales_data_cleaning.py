# Sales Dataset Cleaning and Aggregation
# Author: Akshada Dinde
# Week 3 Client Project

import pandas as pd


def main():
    print("Sales Data Cleaning & Aggregation System")
    print("-----------------------------------------")

    # Load dataset
    df = pd.read_csv("sales_dataset.csv")

    print("\nOriginal Dataset:")
    print(df)

    # Remove missing values
    df_cleaned = df.dropna()

    print("\nDataset After Removing Missing Values:")
    print(df_cleaned)

    # Remove duplicate rows
    df_cleaned = df_cleaned.drop_duplicates()

    print("\nDataset After Removing Duplicates:")
    print(df_cleaned)

    # Calculate average sales per category
    average_sales = df_cleaned.groupby("category")["sales"].mean()

    print("\nAverage Sales Per Category:")
    print(average_sales)

    # Calculate total quantity sold per category
    total_quantity = df_cleaned.groupby("category")["quantity"].sum()

    print("\nTotal Quantity Sold Per Category:")
    print(total_quantity)

    # Save cleaned dataset
    df_cleaned.to_csv("cleaned_sales_dataset.csv", index=False)
    print("\nCleaned dataset saved as 'cleaned_sales_dataset.csv'")


if __name__ == "__main__":
    main()
