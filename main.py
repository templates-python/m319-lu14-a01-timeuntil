"""Calculates the time until a given date or point in time."""

from datetime import datetime


def time_until():
    """
    Reads a date or a date with time from the console and prints the time until then.
    If the point in time has already passed, the time since then is printed.
    :return: None
    """
    print('Would you like to know the time to a date or to a date and time?')
    print('1. date')
    print('2. date and time')
    target = None
    while target is None:
        choice = input('enter 1 or 2: ')
        if choice == '1':
            target = datetime.strptime(input('Enter a date in the format YYYY-MM-DD : '), '%Y-%m-%d')
        elif choice == '2':
            target = datetime.strptime(input('Enter a date in the format YYYY-MM-DD HH:MM:SS : '),
                                       '%Y-%m-%d %H:%M:%S')

    difference = target - datetime.now()
    hours = difference.seconds // 3600
    minutes = difference.seconds // 60 % 60
    seconds = difference.seconds % 60
    if difference.days < 0:
        print(f'The {target} passed for {difference.days} days, {hours} hours, {minutes} minutes, '
              f'and {seconds} seconds')
    else:
        print(f'There are {difference.days} days, {hours} hours, {minutes} minutes, '
              f'and {seconds} seconds until {target}')


if __name__ == '__main__':
    time_until()
