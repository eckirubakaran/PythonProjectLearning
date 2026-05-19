#  # if Statements
#
# # age=int(input("Enter your age:"))
# #
# # if age<18:
# #      print("Your Age is less than 18")
#
# # If Else
#
# # if age>18:
# #     print("Your Age eligible for Voting")
# # else:
# #     print("Your Age Not Eligible for Voting")
#
# #  Ternary Operator
#
# # print("Hello World") if age>18 else print("Hi World")
#
# # Elif
#
# age1=int(input("Enter your age:"))
#
# if age1<=7:
#     print("You is not eligible for Ride")
# elif age1>7 and age1<=14:
#     print("You is eligible under parents supervision")
# else:
#     print("You is eligible for ride")
#
#

# ----------------------------------------------------------------------------------

# Excerise of finding largest number among 3

num1=int(input("Enter a  First number: "))
num2=int(input("Enter a  Second number: "))
num3=int(input("Enter a  Third number: "))

if num1>num2 and num1>num3:
    print(f"num1 : {num1} is the Largest number")
elif num2>num1 and num2>num3:
    print(f"num 2: {num2} is the Largest number")
else:
    print(f"num 3: {num3} is the Largest number")

