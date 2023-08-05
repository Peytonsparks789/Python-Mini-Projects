import time


def choice(outcome, cont, game_over):
    if not outcome:
        print(game_over)
        time.sleep(1)
        exit("Game Over")
    else:
        print(cont)


def main():
    print("Welcome to Trasure Island. \n" + "The goal is to find the treasure")

    print("You approach a forked path. The sign reads danger ahead, pointing to the left. Which way will you go... ")
    while True:
        try:
            path = input()
            match path.lower():
                case "left":
                    choice(True, "The path seems harmless, must have been a mistake", "")
                    break
                case "right":
                    choice(False, "", "Walking along, you fall into a hidden pit with no possible escape.")
                case _:
                    raise Exception("Error, please type left or right")
        except Exception as e:
            print(e)

    print("You reach a river with no bridge in sight. The treasure must be on the other side. Wait or Swim?")
    while True:
        try:
            path = input()
            match path.lower():
                case "wait":
                    choice(True, "Along comes a ferryman willing to take you across the river. Sometimes waiting can pay off.", "")
                    break
                case "swim":
                    choice(False, "", "You jump in the water and are instantly swept away by the tremendous force of the rapids")
                case _:
                    raise Exception("Error, please type left or right")
        except Exception as e:
            print(e)

    print("You Approach a large temple with a red, yellow, and blue door. Which will you enter first.")
    while True:
        try:
            path = input()
            match path.lower():
                case "yellow":
                    choice(True, "The yellow door reveals a golden temple with many riches inside. Choral music ensues, you have found more riches than any man could ever dream of. YOU WIN!", "")
                    break
                case "blue":
                    choice(False, "", "Boulders fall from all sides, this won't end well...")
                case "red":
                    choice(False, "", "A large stone monster awaits you on the other side of the door. You stood no chance")
                case _:
                    raise Exception("Error, please type left or right")
        except Exception as e:
            print(e)


if __name__ == "__main__":
    main()
