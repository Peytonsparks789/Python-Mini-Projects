"""
A class is a way to modularize code by making it applicable to multiple objects. (A waiter and host may be objects of the same class
Classes can be divided up into two major parts:
    1. Attributes
    2. Methods
i.e. Class Waiter:
    Attributes:
        is_holding_plate = True
        tables_responsible = [4, 5, 6]
    Methods:
        def take_order(table, order):
            # Takes order to the chef
        def take_payment(amount):
            # Add money to restaurant
Each object will be able to use these functions, and will have those attributes
"""

"""
TURTLE PRACTICE
from turtle import Turtle, Screen

test_turtle = Turtle()
print(test_turtle)
test_turtle.shape('turtle')
test_turtle.color('DarkSlateGray2')
test_turtle.circle(14, 200)
test_turtle.forward(100)
test_turtle.hideturtle()

my_screen = Screen()
my_screen.exitonclick()
"""

"""
PRETTYTABLE PRACTICE
def pokemon_table():
    pokemon_table_headers = ['Number', 'Name', 'Type']
    pokemon = {
        1: {'Name': 'Bulbasaur', 'Type': 'Grass/Poison'},
        4: {'Name': 'Charmander', 'Type': 'Fire'},
        7: {'Name': 'Squirtle', 'Type': 'Water'}
    }

    # Define our table headers using a list
    table = PrettyTable(pokemon_table_headers)

    # Declare all rows in our table
    for i in pokemon:
        table.add_row([i, pokemon[i]['Name'], pokemon[i]['Type']])

    table.align = 'l'

    print(table)
"""