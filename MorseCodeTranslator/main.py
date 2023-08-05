def translate_to_english(dictionary):
    decoded_message = []
    message = input("Please input your message in morse code ")

    message = message.split()
    for x in message:
        for key, value in dictionary.items():
            if x == value:
                decoded_message.append(key)
            elif x == "":
                break

    print("".join(decoded_message))


def translate_to_morse(dictionary):
    coded_message = []
    message = input("Please input your message in English ")

    for x in message:
        if x == " ":
            coded_message.append("/")
        else:
            for key, value in dictionary.items():
                if x.upper() == key:
                    coded_message.append(value)
                    coded_message.append(" ")
                    break

    print("".join(coded_message))


if __name__ == '__main__':
    # Dictionary representing the morse code chart
    dictionary = {'A': '.-', 'B': '-...',
                  'C': '-.-.', 'D': '-..', 'E': '.',
                  'F': '..-.', 'G': '--.', 'H': '....',
                  'I': '..', 'J': '.---', 'K': '-.-',
                  'L': '.-..', 'M': '--', 'N': '-.',
                  'O': '---', 'P': '.--.', 'Q': '--.-',
                  'R': '.-.', 'S': '...', 'T': '-',
                  'U': '..-', 'V': '...-', 'W': '.--',
                  'X': '-..-', 'Y': '-.--', 'Z': '--..',
                  '1': '.----', '2': '..---', '3': '...--',
                  '4': '....-', '5': '.....', '6': '-....',
                  '7': '--...', '8': '---..', '9': '----.',
                  '0': '-----', ', ': '--..--', '.': '.-.-.-',
                  '?': '..--..', '/': '-..-.', '-': '-....-',
                  '(': '-.--.', ')': '-.--.-'}

    translate_to_morse(dictionary)
    translate_to_english(dictionary)
