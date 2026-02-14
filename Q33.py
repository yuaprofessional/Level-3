#Question
#Check whether a person is eligible to vote

#Logic
#Create a variable
#Take input
#compare it with 18
#print variable

#Steps
# a= mmm
# a < 18 not eligible to vote
# a > 18 eligible to vote

#Code
a = int(input("Age : "))
if( a >= 18):
    print("You are eligible to vote")
elif(a < 18):
    print("You are not eligible to vote")
else:
    print("Invalid Age ")