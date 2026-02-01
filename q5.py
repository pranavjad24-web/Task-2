n=input()
e=o=0
for i in n:
    if int(i)%2==0:
        e+=1
    else:
        o+=1
print(e,o)
