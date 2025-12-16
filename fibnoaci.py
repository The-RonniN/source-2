num = int(input("Enter a number: "))

a, b = 0, 1

for i in range(num):
    print(a, end=" ")  # print numbers in one line
    c = a + b
    a = b
    b = c
