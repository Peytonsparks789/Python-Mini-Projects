# [Interactive Coding Exercise] Leap Year
# Write a program that works out whether if a given year is a leap year.

def main():
    year = int(input("Enter a year: "))

    if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
        print(f"{year} is a leap year")
    else:
        print(f"{year} is not a leap year")


if __name__ == "__main__":
    main()
