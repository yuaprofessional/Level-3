#Question
#Check whether a year is a leap year

#Logic
#Create a variable
#Take input
#compare it with 4
#print variable

#Steps
# a= mmm
# a%4 = 0 leap year
# a%4 != 0 not leap year

#Code
a = int(input("Year : "))
if(a % 400 == 0 or (a % 4 == 0 and a % 100 != 0)):
    print(f"{a} is leap year")
elif(a%4 != 0 ):
    print(f"{a} is not a leap year")
else:
    print("Invalid")