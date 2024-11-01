"""
TODO
  1. Create 3d array of each character
  2. Search left to right, top to bottom for isdigit
  3. If digit, check surrounding array values for char
  4. If char, look for following digits to get whole number
  5. Move past whole number, continue
"""
# import numpy as np

ARRAY = []


def get_array():
    with open('sample.txt', 'r') as file:
        for line in file:
            array_row = []
            line = line.strip()
            for char in line:
                array_row.append(char)
            ARRAY.append(array_row)


def find_num_end(arr_row, pos):
    while True:
        pos += 1
        if pos < len(ARRAY[arr_row]) and ARRAY[arr_row][pos].isdigit():
            continue
        else:
            return pos - 1


def parse_array():
    arr_row = 0
    for row in ARRAY:
        pos = 0
        for char in row:
            if arr_row == 0:
                if char.isdigit():
                    end_pos = find_num_end(arr_row, pos)
                    if row[pos - 1] > 0 \
                        and row[pos - 1] != '.' \
                        and not row[pos - 1].isdigit():
                        valid = True
                    if row[end_pos + 1] < len(ARRAY[row]) \
                        and row[end_pos + 1] != '.' \
                        valid = True
                    """if arr_row != 0:
                        if (end_pos + 1) < len(ARRAY[arr_row]) \
                                and row[end_pos + 1] != '.':
                            print('right')
                            print(char)
                        if not row[pos - 1].isdigit() \
                                and row[pos - 1] != '.':
                            print('left')
                    elif arr_row < len(ARRAY):
    
                    else:
                    """
            else: break
            pos += 1
        arr_row += 1


if __name__ == '__main__':
    get_array()
    parse_array()
