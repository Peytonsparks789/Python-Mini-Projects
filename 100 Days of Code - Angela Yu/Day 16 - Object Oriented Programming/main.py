from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine


menu = Menu()
machine = CoffeeMaker()
money = MoneyMachine()

print(menu.get_items())

drink_order = 'espresso'
drink_order = menu.find_drink(drink_order)

if machine.is_resource_sufficient(drink_order):
    if money.make_payment(drink_order.cost):
        machine.make_coffee(drink_order)
