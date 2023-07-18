from datetime import datetime
from get_time import get_stop_time
import sys


def main():
    stop_hour, stop_minute, stop_second = get_stop_time()

    while True:
        # Print current time to console
        sys.stdout.write(f"\r{datetime.now().strftime('%H:%M:%S')}")
        sys.stdout.flush()

        # Alarm if current time = alarm time
        if datetime.now().strftime("%H:%M:%S") == f"{stop_hour}:{stop_minute}:{stop_second}":
            print("alarm")
            break


if __name__ == "__main__":
    main()