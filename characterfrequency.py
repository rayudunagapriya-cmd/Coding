s=input()
temp=" "
for ch in s:
    print(ch+str(s.count(ch)),end=" ")
temp+=ch