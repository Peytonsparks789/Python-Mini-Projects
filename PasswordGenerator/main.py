import secrets
import string

import os        # Runs terminal commands as necessary
import sys       # Used to exit program when necessary
import platform  # Gets current operating system


def initialize():
    # Checks if script is compatible with operating system and grabs necessary Python libraries
    print("Checking Python modules")
    try:
        import pick
        import curses
        print("All necessary modules installed \n" + "OS compatible")
    except ModuleNotFoundError:
        os_name = platform.system()
        match os_name:
            case "Windows":
                os.system('pip install pick')
                os.system('pip install windows-curses')
            case "Darwin":
                os.system('pip install pick')
                os.system('pip install curses')
            case "Linux":
                os.system('pip install pick')
                os.system('sudo apt-get install libncurses5-dev libncursesw5-dev')
            case _:
                sys.exit("Error: unsupported operating system")


def main():
    initialize()

    from pick import pick

    char_types, char_list = ["Characters in password:", "All", "Special", "Numeric", "Lowercase Alpha", "Uppercase Alpha"], []
    get_length, get_combo = False, False
    pass_len = 0

    # Validate a selection was made, then create the possible character list
    while not get_combo:
        for combo in pick(char_types[1:], char_types[0], multiselect=True):
            match combo[0]:
                case "All": # All Characters
                    [char_list.extend(x) for x in (string.ascii_letters, string.digits, string.punctuation)]
                case "Special":  # Special Characters
                    char_list.extend(string.punctuation)
                case "Numeric":  # Numbers
                    char_list.extend(string.digits)
                case "Lowercase Alpha":  # Lowercase Characters
                    char_list.extend(string.ascii_lowercase)
                case "Uppercase Alpha":  # Uppercase Characters
                    char_list.extend(string.ascii_uppercase)
                case _:  # No selection made
                    break
            get_combo = True

    # Validate and receive user input for password length
    while not get_length:
        try:
            pass_len = int(input("Define password length: "))
            get_length = True
        except ValueError:
            print("Error, value not a number. Please try again.")

    for i in range(pass_len):
        password = "".join(secrets.choice(char_list) for _ in range(pass_len))

    print(password)


if __name__ == '__main__':
    main()
