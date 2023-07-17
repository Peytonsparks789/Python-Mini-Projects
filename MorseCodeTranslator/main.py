
def translate():
    # Dictionary representing the morse code chart
    dictionary = {'A': '.-',     'B': '-...',
                  'C': '-.-.',   'D': '-..',     'E': '.',
                  'F': '..-.',   'G': '--.',     'H': '....',
                  'I': '..',     'J': '.---',    'K': '-.-',
                  'L': '.-..',   'M': '--',      'N': '-.',
                  'O': '---',    'P': '.--.',    'Q': '--.-',
                  'R': '.-.',    'S': '...',     'T': '-',
                  'U': '..-',    'V': '...-',    'W': '.--',
                  'X': '-..-',   'Y': '-.--',    'Z': '--..',
                  '1': '.----',  '2': '..---',   '3': '...--',
                  '4': '....-',  '5': '.....',   '6': '-....',
                  '7': '--...',  '8': '---..',   '9': '----.',
                  '0': '-----',  ', ': '--..--', '.': '.-.-.-',
                  '?': '..--..', '/': '-..-.',   '-': '-....-',
                   '(': '-.--.', ')': '-.--.-'}

    decoded_message = []
    message = input("Please input your message in morse code ")

    message = message.split()
    print(dictionary)

    for key, value in dictionary.items():
        for x in message:
            if x == value:
                decoded_message.append(key)
            else:
                break



    print(message)
    print(decoded_message)


if __name__ == '__main__':
    translate()
