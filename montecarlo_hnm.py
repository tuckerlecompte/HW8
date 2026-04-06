import random
import sys

def f(x):
    result = x**2 - x + 1
    return result

a = int(input("Please input your lower bound, a: "))
b = int(input("Please input your upper bound, b: "))
w = b - a

if a >= b:
    print("a >= b. Please make a < b.")
    sys.exit()
    
n = int(input("Please input number of points, N: "))

if n == 0:
    print("N = 0. Please make N positive.")
    sys.exit()

M = max(f(a), f(b))

hits = 0

for i in range(n):
    x = random.uniform(a, b)
    y = random.uniform(0, M)
    
    if y <= f(x):
        hits += 1
        print(hits)
        
A = (hits / n) * w * M
print(A)