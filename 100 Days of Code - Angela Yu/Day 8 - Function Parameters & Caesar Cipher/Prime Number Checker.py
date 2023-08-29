def main(number):
    for num in range(2, number, 1):
        check = number / num
        # Exit if divisible by number other than 1 or self. Return False
        if check % 1 == 0:
            return False
    # Return True if prime number
    return True


def get_values(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Error: value not a proper input. Please try again")


if __name__ == "__main__":
    number = get_values("Please input a number to check: ")
    check = main(number)

    # Print output depending on result of check
    match check:
        case False:
            print(f"Value '{number}' is not a prime number")
        case _:
            print(f"Value '{number}' is a prime number")
