import sys
number = (input("enter a number "))

#checks number is integer
try:
    num = int(number)
except ValueError:
    print("Number is not an integer! Please try again")
    sys.exit()
    
    
#divides by 2 to check remainder
num = num % 2
if num == 1:
    print("Number is odd")
elif num == 0:
    print("Number is even")



