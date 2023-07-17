from time import perf_counter  # Used to calculate total time to completion


def insertion_sort(sort_array):
    # Get sort start time
    begin_time = perf_counter()

    # Get array length
    array_len = len(sort_array)



    # Calculate total time taken to sort through array
    time_taken = perf_counter() - begin_time

    return sort_array, time_taken
