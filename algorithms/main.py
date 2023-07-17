from algorithm_functions.merge_sort import merge_sort
from algorithm_functions.bubble_sort import bubble_sort


def get_list(file):
    with open(file) as sort_file:
        # Ensures that values are entered as type int when there is no decimal or float when there is one
        array = [float(line) if '.' in line else int(line) for line in sort_file]
        return array


def main():
    sort_filepath = "algorithm_functions/sort.txt"
    sort_array = get_list(sort_filepath)

    sort_array, time_taken = merge_sort(sort_array)
    print(f"Merge Sort completed in {time_taken} seconds", "\n", sort_array, "\n", sep='')

    sort_array, time_taken = bubble_sort(sort_array)
    print(f"Bubble Sort completed in {time_taken} seconds", "\n", sort_array, "\n", sep='')


if __name__ == '__main__':
    main()
