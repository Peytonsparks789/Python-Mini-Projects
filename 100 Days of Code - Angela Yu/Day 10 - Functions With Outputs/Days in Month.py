def is_leap(year):
    """Accepts year as input, then returns True or False depending on whether the year is a leap year"""
    if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
        return True
    else:
        return False


def days_in_month(year, month):
    """Gathers year and month, checks for leap year on current year, then returns total days in the given month"""
    month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    # Adjust list if leap year
    if is_leap(year) is True:
        month_days[1] = 29

    # Return list element based off user input
    return month_days[month - 1]


def get_input():
    """Gathers user input for year and month, sanitizes input to ensure they are valid, then returns them"""
    while True:
        try:
            year = int(input("Enter a year: "))
            break
        except ValueError:
            print("Error: Value not a number")
    while True:
        try:
            month = int(input("Enter a month: "))
            if 1 <= month <= 12:
                break
            else:
                print("Error: Month entered not a value of 1-12")
        except ValueError:
            print("Error: Value not a number")
    return year, month


if __name__ == "__main__":
    year, month = get_input()

    days = days_in_month(year, month)
    print(days)
