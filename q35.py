n=input()
if len(n)==4 and sum(map(int,n))>15:
    print("ACCESS GRANTED")
else:
    print("ACCESS DENIED")
