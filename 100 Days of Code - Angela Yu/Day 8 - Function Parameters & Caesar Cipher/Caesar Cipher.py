import random
import string


def encodeDecode(msg, shft, operator):
    msg = list(msg)
    encoded_msg = []
    letters = list(string.ascii_lowercase)
    numbers = list(string.digits)
    punctuation = list(string.punctuation)
    punctuation.append(' ')
    cipher_characters = letters + numbers + punctuation

    # Iterate through list of characters in msg
    for char in msg:
        # Determine whether character is punctuation, letters, or numbers
        if char in cipher_characters:
            pos = cipher_characters.index(char)
            # Determine whether should encode or decode
            if operator == '+':
                encoded_msg.append(cipher_characters[(pos + shft) % len(cipher_characters)])
            else:
                encoded_msg.append(cipher_characters[(pos - shft) % len(cipher_characters)])
        # Kick out of code from bad character
        else:
            print(f"Error: {char} is an illegal character. Exiting...")
            exit()
    encoded_msg = ''.join(encoded_msg)
    print(cipher_characters)
    return encoded_msg


def get_values(prompt, typing):
    while True:
        try:
            match typing:
                case "string":
                    value = input(prompt)
                case _:
                    value = int(input(prompt))
            return value
        except ValueError:
            print("Error: value not a proper input. Please try again")


if __name__ == "__main__":
    while True:
        while True:
            job_type = get_values("Would you like to encode or decode? ", "string").lower()
            if job_type == 'encode' or job_type == 'decode':
                break
            else:
                print("Error: Selected option not valid")
        message = get_values("Type your message: ", "string").lower()
        shift = get_values("Total shift: ", "int")

        match job_type:
            case 'encode':
                coded_message = encodeDecode(message, shift, '+')
            case _:
                coded_message = encodeDecode(message, shift, '-')

        print(f"Your message is: {coded_message}")

        # Exit code if user is done, else run again
        while True:
            again = get_values("Would you like to encode/decode another message? Y/N", "string").lower()
            if again != 'n' and again != 'y':
                print("Error, not a valid input")
            elif again == 'n':
                exit()
            else:
                break

