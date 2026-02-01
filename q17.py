n=int(input())
c=0
for i in range(1,n+1):
    t=i
    f=1
    while t>0:
        if t%10==4:
            f=0
            break
        t//=10
    if f:
        c+=1
print(c)
