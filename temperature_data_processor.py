# Temperature Data Processing Script
# Author: Akshada Dinde
# Week 1 Client Project

def clean_temperature_data(temperatures):
    """
    Removes invalid temperature values.
    Valid range: -50°C to 60°C
    """
    return [temp for temp in temperatures if -50 <= temp <= 60]


def calculate_average(temperatures):
    """
    Returns average temperature.
    """
    if not temperatures:
        return None
    return sum(temperatures) / len(temperatures)


def find_highest(temperatures):
    """
    Returns highest temperature.
    """
    if not temperatures:
        return None
    return max(temperatures)


def find_lowest(temperatures):
    """
    Returns lowest temperature.
    """
    if not temperatures:
        return None
    return min(temperatures)


def main():
    print("Temperature Data Processing System")
    print("-----------------------------------")

    try:
        # Taking input from user
        user_input = input("Enter temperature values separated by space: ")
        temperatures = [float(temp) for temp in user_input.split()]

        print("\nOriginal Temperature Data:", temperatures)

        # Cleaning data
        cleaned_temperatures = clean_temperature_data(temperatures)

        print("Cleaned Temperature Data:", cleaned_temperatures)

        if not cleaned_temperatures:
            print("No valid temperature data available.")
            return

        # Calculations
        average_temp = calculate_average(cleaned_temperatures)
        highest_temp = find_highest(cleaned_temperatures)
        lowest_temp = find_lowest(cleaned_temperatures)

        print("\nResults:")
        print("Average Temperature:", round(average_temp, 2))
        print("Highest Temperature:", highest_temp)
        print("Lowest Temperature:", lowest_temp)

    except ValueError:
        print("Invalid input! Please enter numeric temperature values only.")


if __name__ == "__main__":
    main()
