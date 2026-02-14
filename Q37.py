#Question
#Check whether a number is divisible by both 3 and 5

#Logic
#Create a variable
#Take input
#compare it with 3 and 5
#print variable

#Steps
# a= mmm
# a % 3 = 0 and a % 5 = 0 true

#Code
a = int(input("Num : "))
if(a % 3 == 0 and a % 5 == 0):
    print(f"{a} is divisible by 3 and 5")
else:
    print(f"{a} is not divisible by 3 and 5")