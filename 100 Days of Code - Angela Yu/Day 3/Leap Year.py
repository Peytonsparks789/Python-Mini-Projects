# [Interactive Coding Exercise] Leap Year
# Write a program that works out whether if a given year is a leap year.

def main():
    leap = ""
    user_input = int(input("Enter a year: "))

    by_4 = user_input % 4
    by_100 = user_input % 100
    by_400 = user_input % 400

    match by_4:
        case 0:
            match by_100:
                case 0:
                    match by_400:
                        case 0:
                            leap = True
                        case _:
                            leap = False
        case _:
            leap = False
    print(f"According to a conveluded case statement, {user_input} = {leap}")

    if by_4 == 0:
        if by_100 == 0:
            if by_400 == 0:
                leap = True
            else: leap = False
    else: leap = False

    print(f"According to the if statement, {user_input} = {leap}")


if __name__ == "__main__":
    main()