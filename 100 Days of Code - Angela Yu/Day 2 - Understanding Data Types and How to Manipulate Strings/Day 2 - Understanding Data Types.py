def data_types():
    # [Interactive Coding Exercise] Data Types
    # Write a program that adds the digits in a 2 digit number. e.g. if the input was 35, then the output should be 3 + 5 = 8\
    print("------------------------------------------------" + "\n"
          "|                  Data Types                  |" + "\n"
          "------------------------------------------------")
    number = input("Enter a two-digit number")
    first_dig = int(number[0])
    second_dig = int(number[1])
    print(first_dig + second_dig)


def bmi_calculator():
    # [Interactive Coding Exercise] BMI Calculator
    # Write a program that calculates the Body Mass Index (BMI) from a user's weight and height.
    print("------------------------------------------------" + "\n"
          "|                BMI Calculator                |" + "\n"
          "------------------------------------------------")
    height = float(input("Please enter your height: "))
    weight = float(input("Please enter your weight: "))

    bmi = round((weight / (height ** 2)))

    print(f"Your BMI is: {bmi}")


def life_in_weeks():
    # [Interactive Coding Exercise] Life in Weeks
    # Create a program using maths and f-Strings that tells us how many days, weeks, months we have left if we live until 90 years old.
    print("------------------------------------------------" + "\n"
          "|                 Life in Weeks                |" + "\n"
          "------------------------------------------------")
    age = int(input("What is your current age? "))

    years = (90 - age)
    months = (years * 12)
    weeks = (years * 52)
    days = (years * 365)

    print(f"You have {days} days, {weeks} weeks, and {months} months left.")


def tip_calculator():
    print("------------------------------------------------" + "\n"
          "|                Tip Calculator                |" + "\n"
          "------------------------------------------------")

    while True:
        try:
            total_bill = float(input("What was the total bill? "))
            if total_bill <= 0:
                raise ValueError("Error, value entered is not an acceptable input. Please try again")
            total_people = int(input("How many people are splitting the bill? "))
            if total_people <= 0:
                raise ValueError("Error, value entered is not an acceptable input. Please try again")
            tip = (float(input("What percent of tip are you leaving? ")))
            if tip < 0:
                raise ValueError("Error, value entered is not an acceptable input. Please try again")
            break
        except ValueError as e:
            print(e)

    cost_per = round(((total_bill + (total_bill * tip / 100)) / total_people), 2)
    print(f"Each person should pay ${cost_per}")


if __name__ == "__main__":
    data_types()
    bmi_calculator()
    life_in_weeks()
    tip_calculator()
