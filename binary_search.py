# def liner_search(arr,x):
#     for i in range(len(arr)):
#         if arr[i]==x:
#             return i
#         return -1
    
# arr ={10,20,30,40}
# x=int (input("enter the number to be found: "))
# result=liner_search(arr,x)


# if result !=-1:
#     print("element  foudn ",result)
# else:
#     print("element not found")    



def binary_search(arr,x):
    low =0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)
        if arr[mid]==x:
            return mid
        elif arr[mid]<x:
            low =mid-1
        else:
            high =mid-1  
    return -1

arr=[10,20,30,40,50,60]
x=int(input("enter the no to search "))
result=binary_search(arr,x)

if result != -1:
    print("elemrnt is at index",result)

else:
    print("element not found ")    






