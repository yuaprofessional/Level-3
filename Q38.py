#Question
#Check whether a character is a vowel

#Logic
#Create a variable
#Take input
#compare it with a , e , i , o , u
#print variable

#Steps
# a= mmm
# a = aeiou true

#Code
a = input("Enter a Character : ")[0].lower()
if(a == "a" or a == "e" or a == "i" or a == "o" or a == "u"):
    print(f"{a} is a vowel")
else:
    print(f"{a} is not a vowel")