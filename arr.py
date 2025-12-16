arr=[20,40,70,80,60,50,]
print("the original arr is : ",arr)

element= int(input("enter the element in the array: "))
position = int(input("enter the position to insert in array: "))
arr.insert(position,element)
print("arra after the insertion of the element: ",arr)


element=int(input("delet an element in the array : "))
if element in arr:
    arr.remove(element)
    print("the array after the deletion of the element: ",arr)
else:
    print("element not found")

element= int(input("enter the element to search: "))
if element in arr:
    print(" the element to searching is :",element)
else:
    print("element not found ")    

arr.sort()
print("array after the sort is : ",arr) 

