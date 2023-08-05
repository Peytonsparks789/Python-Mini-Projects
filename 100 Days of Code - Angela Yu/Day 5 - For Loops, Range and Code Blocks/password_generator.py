import string
import random

special = list(string.punctuation)
numbers = list(string.digits)
letters = list(string.ascii_letters)
char_list = ["letters"]

while True:
    try:
        tot_char = int(input("How many letters would you like in your password? "))
        while True:
            try:
                tot_sym = int(input("How many symbols would you like? "))
                tot_num = int(input("How many numbers would you like? "))
                if tot_sym + tot_num > tot_char:
                    print(
                        "Error: The total number of symbols and numbers cannot exceed the total number of characters.")
                else:
                    break
            except ValueError:
                print("Error: Value not a number")
        break
    except ValueError:
        print("Error, value not a number")

print(tot_char)
print(tot_num)
print(tot_sym)

password = ""
pass_char = random.sample(special, tot_sym) + \
                  random.sample(numbers, tot_num) + \
                  random.sample(letters, (tot_char - (tot_num+tot_sym)))

for i in range(0, len(pass_char)):
    value = random.choice(pass_char)
    password += value
    pass_char.remove(value)
print(password)
