
# Palindrome Check
Num=int(input("Enter Your Number (For Palindrome Check) : "))
num=Num
Rev=0
while Num>0:
    No=Num%10
    Rev=Rev*10+No
    Num=Num//10
if Rev==num:
    print("Your Number Is A Palindrome Number")
else:
    print ("Your Number Is Not A Palindrome Number")

# Count The Number Of Vowels

Text=input("Enter Your Text(For Vowel Check) : ")
txt=Text.lower()

a=txt.count("a")
e=txt.count("e")
i=txt.count("i")
o=txt.count("o")
u=txt.count("u")
print("a =",a,":","e =",e,":","i =",i,":","o =",o,":","u =",u)

# Find The Longest Word

Ltxt=input("Enter Your Text (For Finding The Longest Word) : ")
List=Ltxt.split()
Longest = len(List[0])

for word in List:
    n = len(word)
    if n > Longest:
        Longest=n
        longword = word
print("longest word: ",longword)


# Count Words In A Santence

txt2=input("Enter The Text Here (For Word In A Sentence)")
word1=txt2.count(" ")
word2=txt2.count(",")
word3=txt2.count(".")
print (word1+word2+word3)

