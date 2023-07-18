def get_meridiem():
    while True:
        try:
            meridiem = input("am/pm ").lower()
            if meridiem == "am" or meridiem == "pm":
                return meridiem
            else:
                raise Exception("Error, please format meridiem as am or pm... ")
        except Exception as e:
            print(e)
            continue


def get_hour():
    while True:
        try:
            hour = int(input("Hour "))
            if hour in range(1, 12, 1):
                return hour
            else:
                raise Exception("Error, please format hour in standard time (1-12)")
        except Exception as e:
            print(e)
            continue


def get_other(time):
    while True:
        try:
            minute = int(input(time))
            if minute in range(0, 60, 1):
                return minute
            else:
                raise Exception("Error, minutes not in range 0-60")
        except Exception as e:
            print(e)
            continue




def get_stop_time():
    stop_hour = get_hour()
    stop_minute = get_other("minute ")
    stop_second = get_other("seconds ")
    meridiem = get_meridiem()

    if meridiem == "pm":
        stop_hour += 12

    return stop_hour, stop_minute, stop_second
