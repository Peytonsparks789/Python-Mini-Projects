"""
You are going to write a program that will select a random name from a list of names. The person selected will have to pay for everybody's food bill.

Important: You are not allowed to use the choice() function.

Line 8 splits the string names_string into individual names and puts them inside a List called names. For this to work, you must enter all the names as names followed by comma then space. e.g. name, name, name
"""

import random


def main():
    while True:
        names = input("Enter names separated by a comma and a space: ").split(", ")
        if all(name.isalpha() for name in names):
            break
        else:
            print("Invalid input. Please enter only letters separated by a comma and a space.")

    buyer = random.randint(0, len(names) - 1)

    print(names[buyer])


if __name__ == "__main__":
    main()