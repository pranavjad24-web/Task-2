n=input()
s=0
p=1
for i in n:
    s+=int(i)
    p*=int(i)
if s%2==0 and p%3==0:
    print("VALID")
else:
    print("INVALID")
