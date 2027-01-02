s=input()
temp=" "
for ch in s:
    if ch not in temp:
        print(":",s.count(ch))
        temp+=ch