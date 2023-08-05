# [Interactive Coding Exercise] Odd or Even? Introducing the Modulo
# Write a program that interprets the Body Mass Index (BMI) based on a user's weight and height.

def main():  # First part of code re-used from Day 2
    print("------------------------------------------------" + "\n"
          "|                BMI Calculator                |" + "\n"
          "------------------------------------------------")
    height = float(input("Please enter your height: "))
    weight = float(input("Please enter your weight: "))

    bmi = round((weight / (height ** 2)))

    if bmi < 18.5:
        group = "underweight"
    elif bmi < 25:
        group = "a normal weight"
    elif bmi < 30:
        group = "slightly overweight"
    elif bmi < 35:
        group = "obese"
    else:
        group = "clinically obese"

    print(f"Your BMI is {bmi}, you are {group}")


if __name__ == "__main__":
    main()
