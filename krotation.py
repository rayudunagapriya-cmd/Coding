n=int(input())
a=list(map(int,input().split()))
k=int(input())
t=[]
for i in range(k,n):
    t.append(a[i])
for j in range(k):
    t.append(a[i])
print(*t)
