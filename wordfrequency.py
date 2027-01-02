s=input()
w=s.split()
k=[]
for ch in w:
    if ch not in k:
        print(ch,":",w.count(ch))
        k.append(ch)
