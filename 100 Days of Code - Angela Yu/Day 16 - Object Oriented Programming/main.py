import os
import time

from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

machine_on = True
menu = Menu()
machine = CoffeeMaker()
money = MoneyMachine()


while machine_on:
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

    try:
        drink_order = input(f'What would you like to drink? {menu.get_items()}: ')

        if drink_order in menu.get_items():
            drink_order = menu.find_drink(drink_order)

            if machine.is_resource_sufficient(drink_order):
                if money.make_payment(drink_order.cost):
                    machine.make_coffee(drink_order)
        elif drink_order == 'off':
            print('Goodbye...')
            machine_on = False
        elif drink_order == 'report':
            clear_screen()
            machine.report()
            money.report()
        else:
            raise ValueError

    except ValueError:
        print('Error, input not valid')
