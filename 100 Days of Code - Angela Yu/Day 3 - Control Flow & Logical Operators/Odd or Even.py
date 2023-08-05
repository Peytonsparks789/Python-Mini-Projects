# [Interactive Coding Exercise] Odd or Even? Introducing the Modulo
# Write a program that works out whether if a given number is an odd or even number.

def main():
    # Get remainder of user input
    user_input = (int(input("Enter a number: "))) % 2

    # Check whether modulo is 0 or some other value
    match user_input:
        case 0:
            print("Even")
        case _:
            print("Odd")


if __name__ == "__main__":
    main()