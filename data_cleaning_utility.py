# Employee Data Cleaning Utility
# Author: Akshada Dinde
# Week 2 Client Project

def remove_duplicates(data):
    """
    Removes duplicate employee records based on ID.
    """
    unique_data = {}
    for employee in data:
        emp_id = employee["id"]
        if emp_id not in unique_data:
            unique_data[emp_id] = employee
    return list(unique_data.values())


def filter_salary(data, min_salary=30000):
    """
    Filters employees with salary greater than given amount.
    """
    return [emp for emp in data if emp["salary"] > min_salary]


def sort_by_salary(data):
    """
    Sorts employees in ascending order of salary.
    """
    return sorted(data, key=lambda x: x["salary"])


def count_employees(data):
    """
    Returns total number of employees.
    """
    return len(data)


def main():
    print("Employee Data Cleaning System")
    print("--------------------------------")

    # Sample Employee Data
    employees = [
        {"id": 1, "name": "Rahul", "salary": 25000},
        {"id": 2, "name": "Priya", "salary": 40000},
        {"id": 3, "name": "Amit", "salary": 35000},
        {"id": 2, "name": "Priya", "salary": 40000},  # Duplicate
        {"id": 4, "name": "Sneha", "salary": 28000}
    ]

    print("\nOriginal Data:")
    print(employees)

    # Remove duplicates
    employees = remove_duplicates(employees)
    print("\nAfter Removing Duplicates:")
    print(employees)

    # Filter salary
    employees = filter_salary(employees)
    print("\nAfter Filtering Salary > 30000:")
    print(employees)

    # Sort by salary
    employees = sort_by_salary(employees)
    print("\nAfter Sorting by Salary:")
    print(employees)

    # Count employees
    total = count_employees(employees)
    print("\nTotal Employees After Cleaning:", total)


if __name__ == "__main__":
    main()
