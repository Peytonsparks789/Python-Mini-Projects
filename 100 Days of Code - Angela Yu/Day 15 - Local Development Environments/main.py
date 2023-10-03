import os
import time

FLAVORS = {
    "espresso": {
        "ingredients": {"water": 50, "coffee": 18},
        "price": 1.50
    },
    "latte": {
        "ingredients": {"water": 200, "coffee": 24, "milk": 150},
        "price": 2.50
    },
    "cappuccino": {
        "ingredients": {"water": 250, "coffee": 24, "milk": 100},
        "price": 3.00
    }
}
RESOURCES = {"water": 300, "milk": 200, "coffee": 100}
RESOURCE_UNITS = {"water": "ml", "milk": "ml", "coffee": "g"}


def vending_machine():
    def display_resources():
        for i in RESOURCES:
            print(f"{i}: {RESOURCES[i]}{RESOURCE_UNITS[i]}")

    def clear_screen():
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')

    def get_coins():
        while True:
            try:
                quarters = int(input('How many quarters? '))
                dimes = int(input('How many dimes? '))
                nickels = int(input('How many nickels? '))
                pennies = int(input('How many pennies? '))
                total = (quarters * 0.25) + (dimes * 0.10) + (nickels * 0.05) + (pennies * 0.01)
                return total
            except ValueError:
                print("Error, value not acceptable...")
                clear_screen()

    def check_resources(user_input):
        for i in FLAVORS[user_input]['ingredients']:
            if (RESOURCES[i] - FLAVORS[user_input]['ingredients'][i]) < 0:
                print(f'Insufficient remaining ingredients to brew {user_input}')
                menu()

    def serve_drink(user_input):
        for i in FLAVORS[user_input]['ingredients']:
            RESOURCES[i] = RESOURCES[i] - FLAVORS[user_input]['ingredients'][i]
        print(f"Here is your {user_input}, have a great day!")

    def check_total(tot_coins, user_input):
        drink_total = FLAVORS[user_input]['price']
        if tot_coins == drink_total:
            serve_drink(user_input)
        elif tot_coins > drink_total:
            serve_drink(user_input)
            print(f'Total Money: ${round(tot_coins, 2)} \nTotal Drink Cost: ${round(drink_total, 2)} \nRefunding ${round((tot_coins - drink_total), 2)}')
        else:
            print(f'Total Money: ${round(tot_coins, 2)} \nTotal Drink Cost: ${round(drink_total, 2)} \nInsufficient funds, refunding ${round(tot_coins, 2)}')

    def menu():
        while True:
            try:
                user_input = input("What would you like? ").lower()
                clear_screen()
                if user_input in FLAVORS.keys():
                    check_resources(user_input)
                    total = get_coins()
                    check_total(total, user_input)
                elif user_input == "resources":
                    display_resources()
                elif user_input == 'off':
                    exit()
                else:
                    raise ValueError
            except ValueError:
                print("Error, value not acceptable...")
                clear_screen()

    menu()


if __name__ == "__main__":
    vending_machine()
