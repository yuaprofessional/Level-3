#Question
#Check whether a number is even or odd

#Logic
#Create a variable
#Take input
#if it is divisible by 2 then even or odd
#print variable

#Steps
# a= mmm
# a%2 = 0 even

#Code
a = int(input("Num : "))
if( a % 2 == 0 ):
    print("Even")
elif(a % 2 != 0):
    print("Odd")
else:
    print("Invalid")
