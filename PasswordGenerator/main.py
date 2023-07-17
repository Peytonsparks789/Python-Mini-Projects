import secrets
import string

# Necessary to check if packages are installed
import os
import subprocess


def check_and_install_pick():
    try:
        from pick import pick
    except ImportError:
        print("Pick package not found. Installing...")
        if os.name == "nt":
            subprocess.check_call(["python", "-m", "pip", "install", "pick"])
        else:
            subprocess.check_call(["pip3", "install", "pick"])
        print("Pick package installed successfully.")


def main():
    check_and_install_pick()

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
