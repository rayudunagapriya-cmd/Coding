n=int(input())
a=0
b=1
l=[]
if n==1:
    print(0)
else:
    l.append(a)
    l.append(b)
for i in range(2,n):
    c=a+b
    l.append(c)
    a=b 
    b=c
    print(*1)