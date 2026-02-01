c=int(input())
ok=False
for _ in range(3):
    try:
        if int(input())==c:
            ok=True
    except:
        pass
print("ACCESS GRANTED" if ok else "CARD BLOCKED")
