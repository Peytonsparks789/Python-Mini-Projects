from time import perf_counter  # Used to calculate total time to completion


def bubble_sort(sort_array):
    # Get sort start time
    begin_time = perf_counter()

    # Get array length
    array_len = len(sort_array)

    for i in range(array_len):
        swapped = False
        # Move through array
        for j in range(0, array_len - i - 1):
            if sort_array[j] > sort_array[j + 1]:
                temp = sort_array[j]
                sort_array[j] = sort_array[j + 1]
                sort_array[j + 1] = temp

                # Set swapped to true
                swapped = True
        # If a value wasn't swapped on current iteration, break
        if not swapped:
            break

    # Calculate total time taken to sort through array
    time_taken = perf_counter() - begin_time

    return sort_array, time_taken
