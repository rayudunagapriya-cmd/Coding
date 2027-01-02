s=input()
v="aeiouAEIOU"
v0=c0=spe=spa=0
for i in s:
    if i in v:
        v0+=1
    elif i.isalpha():
          c0+=1
    elif i.isspace():
         spa+=1
    else:
         spe+=1
    s2=s.split()
    print("Vowels:",v0)
    print("consonants:",c0)
    print("spaces:",spa)
    print("special character:",spe)
    print("words:",len(s2))
