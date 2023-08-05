# [Interactive Coding Exercise] Love Calculator
# Write a simple program to test the compatibility of two people

def calculate(f_name, s_name, check_list):
    check_list = list(check_list)
    check = 0

    for x in range(len(f_name)):
        if f_name[x] in check_list:
            check += 1
    for i in range(len(s_name)):
        if s_name[i] in check_list:
            check += 1

    return check


def main():
    first_name = input("Enter your name: ")
    second_name = input("Enter you're lovers name: ")

    true_check = calculate(first_name.upper(), second_name.upper(), "TRUE")
    love_check = calculate(first_name.upper(), second_name.upper(), "LOVE")
    score = str(true_check) + str(love_check)

    if int(score) < 10 or int(score) > 90:
        print(f"Your score is {score}, you go together like coke and mentos.")
    elif 50 > int(score) > 40:
        print(f"Your score is {score}, you are alright together.")
    else:
        print(f"Your score is {score}.")

    print(score)





if __name__ == "__main__":
    main()