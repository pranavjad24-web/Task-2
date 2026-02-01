b=int(input())
if b<10000:
    r=0.03
elif b<=50000:
    r=0.05
else:
    r=0.07
print(b*r/12)
