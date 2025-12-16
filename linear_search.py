def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# Fixed array
arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]

# Get target input from user
target = int(input("Enter the number to search: "))

# Perform linear search
result = linear_search(arr, target)

if result != -1:
    print(f"Found at index: {result}")
else:
    print("Not found in the array")
