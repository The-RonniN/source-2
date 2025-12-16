def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

my_list = [40, 20, 75, 2, 55, 10, 5]
print(f"Original list: {my_list}")
bubble_sort(my_list)
print(f"Sorted list:   {my_list}")
