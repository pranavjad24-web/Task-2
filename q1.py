n=input()
l=len(n)//2
if sum(map(int,n[:l]))==sum(map(int,n[l:])):
    print("BALANCED")
else:
    print("NOT BALANCED")
