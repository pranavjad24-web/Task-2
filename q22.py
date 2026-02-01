l,w,h=map(int,input().split())
if l>0 and w>0 and h>0 and l+w+h<=150:
    print("ACCEPTED")
else:
    print("REJECTED")
