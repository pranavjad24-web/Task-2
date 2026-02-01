import math
n=int(input())
s=0
t=n
while t>0:
    s+=math.factorial(t%10)
    t//=10
print("STRONG" if s==n else "NOT STRONG")
