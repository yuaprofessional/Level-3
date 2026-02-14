#Question
#Find the largest of three numbers

#Logic
#Create three variable
#Take input
#compare it with other num 
#print variable

#Steps
# a= mmm
# b= mm
# c= mm 
# a < b and c < b b is greater 
# a > b and a > c a is greater
# c > a and c > b c is greater

#Code
a = float(input("Num1 : "))
b = float(input("Num2 : "))
c = float(input("Num3 : "))
if(a > b and a > c):
    print(f"{a} is greater")
elif(b > a and b > c):
    print(f"{b} is greater")
elif(c > a and c > b):
    print(f"{c} is greater")
else:
    print("Invalid")