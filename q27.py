b,d=map(int,input().split())
if b<20:
    print(0)
else:
    h=0
    while b>=20:
        b-=d
        h+=1
    print(h)
