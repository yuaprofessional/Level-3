#Question
#Find the larger of two numbers

#Logic
#Create two variable
#Take input
#compare it with other num 
#print variable

#Steps
# a= mmm
# b= mm
# a < b b is greater 
# a > b a is greater

#Code
a = float(input("Num1 : "))
b = float(input("Num2 : "))
if(a > b):
    print(f"{a} is greater than {b}")
elif(b > a):
    print(f"{b} is greater than {a}")
else:
    print("Both are equal")