l,p=map(float,input().split())
a=int(l*p)
d=a%10
print(a-d if d<5 else a+(10-d))
