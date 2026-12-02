# concatenation strings
s: str = "Hello"
s += str(10)
print(s)

# string interpolation
name = "Haim"
age = 45
print(f'{name} is {age} years old')
s = f"{name} is {age} years old"
# Haim is 45 years old

def add(num1: int, num2: int):
    return num1 + num2

print(f"Sum of 10 and 20 = {add(10,20)}")

# decimal, binary, octal, hexadecimal
"""
 decimal | binary
 _________________
    0       0
    1       1
    2       10
    3       11
    4       100
    5       101
    6       110
    7       111
    8       1000
    9       1001
"""
n = 9
print(bin(n))
# (0b)1001
print(bin(127))
# (0b)1111111
# byte -> [0]1[1][1][1][1][1][1][1]
print(bin(32767))
# (0b)111111111111111
# 2 bytes -> [0][1][1][1][1][1][1][1].[1][1][1][1][1][1][1][1]
n1 = 0b1111111111111111111111111111111
print(n1)

n1 = 0o23415
print(n1)

n1 = 0xf114aa
print(n1)