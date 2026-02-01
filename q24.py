h,m,x=map(int,input().split())
m+=x
h=(h+m//60)%24
m%=60
print(h,m)
