def get_min_max_inner(arr, left_index, right_index, depth=0):
    indent = "  " * depth
    print(f"{indent}Processing range [{left_index}:{right_index}] -> {arr[left_index:right_index+1]}")

    # only one element
    if left_index == right_index:
        print(f"{indent}Base case: one element {arr[left_index]}")
        return arr[left_index], arr[left_index]

    # get index for division
    mid_index = (left_index + right_index) // 2
    print(f"{indent}Splitting at index {mid_index}")

    # call for both parts of the division
    left_min, left_max = get_min_max_inner(arr, left_index, mid_index, depth + 1)
    right_min, right_max = get_min_max_inner(arr, mid_index + 1, right_index, depth + 1)

    result_min = left_min if left_min < right_min else right_min
    result_max = left_max if left_max > right_max else right_max

    print(f"{indent}Combine results for [{left_index}:{right_index}] -> min={result_min}, max={result_max}")

    return result_min, result_max


# wrapper convenience
def get_min_max(arr):
    if not arr:
        raise ValueError("Array can't be empty")
    return get_min_max_inner(arr, 0, len(arr) - 1)


# Usage
numbers = [7, 2, 4, 6, 1, 9, 3, 8, 5]
result = get_min_max(numbers)
print("\nFinal result:", result) 
