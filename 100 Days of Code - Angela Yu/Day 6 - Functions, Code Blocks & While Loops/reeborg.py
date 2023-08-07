# Link to Reeborgs World
# https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Alone&url=worlds%2Ftutorial_en%2Falone.json

# Hurdle 1 Challenge
# https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%201&url=worlds%2Ftutorial_en%2Fhurdle1.json

# Hurdle 2 Hurdle Challenge
# https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%202&url=worlds%2Ftutorial_en%2Fhurdle2.json

# Hurdle 3 Challenge
# https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%203&url=worlds%2Ftutorial_en%2Fhurdle3.json

# Hurdle 4 Challenge
# https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%204&url=worlds%2Ftutorial_en%2Fhurdle4.json

# Maze Challenge
# https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Maze&url=worlds%2Ftutorial_en%2Fmaze1.json


"""My Hurdle 1 solution:"""


def turn_right():
    for turn in range(0, 3, 1):
        turn_left()


def hurdle():
    move()
    turn_left()
    move()
    for turn in range(0, 2, 1):
        turn_right()
        move()
    turn_left()


def main():
    for hurdle in range(0, 6, 1):
        hurdle()


main()


"""My Hurdle 2 solution"""


def turn_right():
    for turn in range(0, 3, 1):
        turn_left()


def hurdle():
    move()
    turn_left()
    move()
    for turn in range(0, 2, 1):
        turn_right()
        move()
    turn_left()


def main():
    while not at_goal():
        hurdle()


main()


"""My Hurdle 3 solution"""


def turn_right():
    for turn in range(0, 3, 1):
        turn_left()


def hurdle():
    turn_left()
    move()
    for turn in range(0, 2, 1):
        turn_right()
        move()
    turn_left()


def main():
    while not at_goal():
        if wall_in_front():
            hurdle()
        else:
            move()


main()


"""My Hurdle 4 solution"""


def turn_right():
    for turn in range(0, 3, 1):
        turn_left()


def check():
    turn_right()
    if wall_in_front():
        turn_left()
        return False
    else:
        return True


def hurdle():
    turn_left()
    keep_going = check()
    while not keep_going:
        move()
        keep_going = check()
    move()
    turn_right()
    while not wall_in_front():
        move()
    turn_left()


def main():
    while not at_goal():
        if wall_in_front():
            hurdle()
        else:
            move()


main()


""" Maze solution"""


def turn_right():
    for turn in range(0, 3, 1):
        turn_left()


def main():
    while not wall_in_front():
        move()
    turn_left()
    while not at_goal():
        if right_is_clear():
            turn_right()
            move()
        else:
            turn_left()


main()