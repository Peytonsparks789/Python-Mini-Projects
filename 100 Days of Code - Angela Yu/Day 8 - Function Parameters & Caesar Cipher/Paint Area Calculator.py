from math import ceil


# Calculates and rounds total cans required
def calculate(c, h, w):
    t = ceil((h * w) / c)
    return t


# Validates and returns all user input
def get_values(prompt):
    while True:
        try:
            value = float(input(prompt))
            # Set to type int only if value does not have value other than 0 after decimal
            if value % 1 == 0:
                value = int(value)
            return value
        except ValueError:
            print("Error: value not a proper input. Please try again")


if __name__ == "__main__":
    # Gathers user input using get_values function
    height = get_values(f"What is the height of the wall? (meters) ")
    width = get_values(f"What is the width of the wall? (meters) ")
    coverage = get_values(f"How much of the wall does the paint cover per can? (meters squared) ")

    # Calculates total cans required to paint a wall
    total_cans = calculate(coverage, height, width)

    print(f"You will need {total_cans} cans of paint to paint a wall that is {width}×{height} meters")
