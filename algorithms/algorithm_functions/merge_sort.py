from time import perf_counter  # Used to calculate total time to completion


def merge_sort(sort_array):
    # Get sort start time
    begin_time = perf_counter()

    # If the array is greater than one, perform sort
    if len(sort_array) > 1:
        # Split array and round number down
        split_array = len(sort_array) // 2
        left_array = sort_array[:split_array]
        right_array = sort_array[split_array:]

        # Split the left and right array again
        merge_sort(left_array)
        merge_sort(right_array)

        # Keys for left, right, and sort_array
        i = j = k = 0

        # Iterate through left or right array, sorting when left or right key is less than the other
        while i < len(left_array) and j < len(right_array):
            if left_array[i] <= right_array[j]:
                sort_array[k] = left_array[i]
                i += 1
            else:
                sort_array[k] = right_array[j]
                j += 1
            k += 1

        # For leftover elements
        while i < len(left_array):
            sort_array[k] = left_array[i]
            i += 1
            k += 1

        while j < len(right_array):
            sort_array[k] = right_array[j]
            j += 1
            k += 1

    # Calculate total time taken to sort through array
    time_taken = perf_counter() - begin_time

    return sort_array, time_taken
