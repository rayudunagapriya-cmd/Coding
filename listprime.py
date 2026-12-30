def isprime(n):
    for i in range(2,n):
        if n%i==0:
            return False
    return True
n=int(input())
a=list(map(int,input().split()))
for i in sorted(a):
    if isprime(i):
        print(i,end=" ")
