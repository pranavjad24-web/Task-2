n=input()
s=sum(map(int,n))
if s%3==0 and int(n[-1])%2==0:
    print("VALID")
else:
    print("INVALID")
