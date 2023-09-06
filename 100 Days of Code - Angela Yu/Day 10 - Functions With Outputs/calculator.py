import os

from art import logo


def get_values(prompt, typing):
    while True:
        try:
            match typing:
                case "string":
                    value = input(prompt).lower()
                    while value not in ["y", "n"]:
                        print("Error: invalid input. Please try again.")
                        value = input(prompt).lower()
                case "operator":
                    value = input(prompt)
                    while value not in ["+", "-", "*", "/"]:
                        print("Error: invalid operator. Please try again.")
                        value = input(prompt)
                case _:
                    value = int(input(prompt))
            return value
        except ValueError:
            print("Error: value not a proper input. Please try again")


def calculator():
    def add(f_num, l_num):
        return f_num + l_num

    def subtract(f_num, l_num):
        return f_num - l_num

    def multiply(f_num, l_num):
        return f_num * l_num

    def divide(f_num, l_num):
        return f_num / l_num

    while True:
        print(logo)
        f_num = get_values("What is the first number", int)
        operator = get_values("What is the operator", "operator")
        l_num = get_values("What is the second number", int)

        match operator:
            case "+":
                output = add(f_num, l_num)
            case "-":
                output = subtract(f_num, l_num)
            case "*":
                output = multiply(f_num, l_num)
            case _:
                if l_num == 0:
                    print("Error: Cannot divide by 0")
                    break
                output = divide(f_num, l_num)
        print(output)

        end_calc = get_values("Would you like to continue?", "string")
        if end_calc == "n":
            break
        os.system('cls')


if __name__ == "__main__":
    calculator()
