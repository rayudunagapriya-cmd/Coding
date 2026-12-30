s=input()
v="aeiouAEIOU"
c1=0
c2=0
for i in s:
    if i in v:
        c1+=1
    else:
        c2+=1
print("vowels:",c1)
print("consonants:",c2)
