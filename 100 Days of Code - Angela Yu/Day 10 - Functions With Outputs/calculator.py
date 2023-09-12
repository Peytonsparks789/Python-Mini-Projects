import os
from art import logo


def calculator():
    """
    Simple calculator that takes two numbers and performs some operation on them.
    """
    def add(f_num, l_num):
        """
        Calculates the sum of two numbers.
        :param f_num: The first number provided by the user for a given calculation.
        :param l_num: The second number provided by the user for a given calculation.
        :return: The output of the given calculation using the numbers for f_num and l_num.
        """
        return f_num + l_num

    def subtract(f_num, l_num):
        """
        Calculates the difference between two numbers.
        :param f_num: The first number provided by the user for a given calculation.
        :param l_num: The second number provided by the user for a given calculation.
        :return: The output of the given calculation using the numbers for f_num and l_num.
        """
        return f_num - l_num

    def multiply(f_num, l_num):
        """
        Calculates the product of two numbers.
        :param f_num: The first number provided by the user for a given calculation.
        :param l_num: The second number provided by the user for a given calculation.
        :return: The output of the given calculation using the numbers for f_num and l_num.
        """
        return f_num * l_num

    def divide(f_num, l_num):
        """
        Calculates the quotient of two numbers.
        :param f_num: The first number provided by the user for a given calculation.
        :param l_num: The second number provided by the user for a given calculation.
        :return: The output of the given calculation using the numbers for f_num and l_num.
        """
        return f_num / l_num

    def clear_calc(error, error_msg):
        """
        Clears the calculator and prints error messages if any are provided.
        :param error: Boolean value that if True, prints error_msg to console.
        :param error_msg: The error message provided, that will be printed to console.
        """
        if error:
            print(error_msg)
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')

    def get_values(prompt, typing):
        """
        Checks values of an input, then returns the value after the given input is acceptable under some given parameters.

        Possible Typing Values: For more information on typing refer to the respective param.
            operator: Determines the mathematical operator the user wants to use. Possible values are +, -, *, /.
            exit: Determines whether the user wants to exit the function, or continue in some way. Possible values as n, y, yy.
            _: A general clause that runs if no typing matches from above. This will default to set the input to type float for validation.
        :param prompt: The string printed to guide the user for how to fill out a given input.
        :param typing: The type of input that is expected.
        :return: Returns user input regarding a certain typing.
        """
        while True:
            try:
                match typing:
                    case "exit":
                        value = input(prompt).lower()
                        while value not in ["y", "n", "yy"]:
                            print("Error: invalid input. Please try again.")
                            value = input(prompt).lower()
                    case "operator":
                        value = input(prompt)
                        while value not in ["+", "-", "*", "/"]:
                            print("Error: invalid operator. Operator must be +, -, *, or /. Please try again.")
                            value = input(prompt)
                    case _:
                        value = float(input(prompt))
                return value
            except ValueError:
                print("Error: value not a proper input. Please try again")

    end_menu = {
        "y": "Type 'y' to clear the calculator",
        "yy": "Type 'yy' to calculate using your previous result",
        "n": "Type 'n' to exit"
    }

    while True:
        print(logo)
        f_num = get_values("What is the first number ", int)
        while True:
            operator = get_values("What is the operator ", "operator")
            l_num = get_values("What is the second number ", int)

            match operator:
                case "+":
                    output = add(f_num, l_num)
                case "-":
                    output = subtract(f_num, l_num)
                case "*":
                    output = multiply(f_num, l_num)
                case _:
                    try:
                        output = divide(f_num, l_num)
                    except ZeroDivisionError:
                        clear_calc(True, "Error: division by zero")
                        break

            print(f"{f_num} {operator} {l_num} = {output}")

            end_calc = get_values("\n".join([f"{key}: {value}" for key, value in end_menu.items()])+"\n", "exit")
            match end_calc:
                case "y":
                    clear_calc(False, "")
                    break
                case "yy":
                    f_num = output
                    clear_calc(False, "")
                    print(logo)
                case _:
                    exit()


if __name__ == "__main__":
    calculator()
