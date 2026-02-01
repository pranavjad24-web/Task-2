n=int(input())
m=10**9
for _ in range(n):
    t=int(input())
    if t<m:
        m=t
print(m)
