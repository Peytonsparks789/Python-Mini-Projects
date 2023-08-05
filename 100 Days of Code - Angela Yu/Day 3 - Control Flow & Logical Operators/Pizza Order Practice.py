# [Interactive Coding Exercise] Pizza Order Practice
# Take a users order and create the user's final bill
from pick import pick


def initialize():
    import os, platform, sys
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
    sizes = ["Small", "Medium", "Large"]
    yn = ["Yes", "No"]
    bill = 0

    pizza_size = pick(sizes, "What size pizza are you ordering?")
    pepperoni = pick(yn, "Add pepperonis?")
    extra_cheese = pick(yn, "Add extra cheese?")

    match pizza_size[0]:
        case "Small":
            bill += 15
            if pepperoni[0] == "Yes":
                bill += 2
        case "Medium":
            bill += 20
            if pepperoni[0] == "Yes":
                bill += 3
        case _:
            bill += 25
            if pepperoni[0] == "Yes":
                bill += 3
    if extra_cheese[0] == "Yes":
        bill += 1

    print(
         "--------------------------------------" + "\n" +
         "           Your Final Bill           " + "\n" +
         f"                  {bill}               " + "\n" +
         "--------------------------------------"
    )


if __name__ == "__main__":
    main()
