from win10toast import ToastNotifier
from time import sleep
from datetime import datetime, time

def main():
    n = ToastNotifier()

    notifier = input("Do you want to stand or sit? (0 or 1) ")

    current_time = datetime.now().time().replace(microsecond=0)
    end_time = time(18, 0, 0)
    print(current_time)
    print(end_time)

    while current_time < end_time:
        match notifier:
            case "1":
                current_time = datetime.now().time().replace(microsecond=0)
                n.show_toast("Standing Notifier", "Time to sit down!", duration=5)
                notifier = "0"
                sleep(3600)
            case "0":
                current_time = datetime.now().time().replace(microsecond=0)
                n.show_toast("Standing Notifier", "Time to stand up!", duration=5)
                notifier = "1"
                sleep(3600)
    print("timer done")


if __name__ == '__main__':
    main()
