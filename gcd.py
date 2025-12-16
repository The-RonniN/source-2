def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print(gcd(12, 18))  
# the gcd is gratest common divisor of the given number in it 
