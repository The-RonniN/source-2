def bubbleSort(arr):
    n = len(arr)
    
    for i in range(n - 1):
        
        for j in range(n - 1 - i):
            
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j] 

arr = [64, 34, 25, 12, 22, 11, 90]
print("Original array:", arr)
bubbleSort(arr)
print("Sorted array:", arr)
