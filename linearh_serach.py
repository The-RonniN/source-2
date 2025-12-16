def liner_search(arr,x):
    for i in range(len(arr)):
        if arr[i]==x:
            return i
        return -1
    
arr =[10,20,30,40]
x=int (input("enter the number to be found: "))
result=liner_search(arr,x)


if result !=-1:
    print("element  foudn ",result)
else:
    print("element not found")    