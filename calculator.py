# python program for simple colculater
# function to odd tow numbers

def sum(num1, num2):
    return num1+num2
# function to subtract tow numbers.


def sub(num1, num2):
    return num1-num2
# function to multipy tow numbers.


def mul(num1, num2):
    return num1*num2
# function to divide tow numbers.


def Div(num1, num2):
    return num1/num2


print("""please select operation
    1-Add
    2-subtract
    3-multiply
    4-divide""")

# Take input from user:
select = int(input("select operation from 1,2,3,4: "))

# #Take tow number from user:
x = int(input("Enter the first number: "))
y = int(input("Enter the second number: "))
if select == 1:
    print(x, "+", y, "=", sum(x, y))
elif select == 2:
    print(x, "-", y, "=", sub(x, y))
elif select == 3:
    print(x, "*", y, "=", mul(x, y))
elif select == 4:
    print(x, "/", y, "=", Div(x, y))
else:
    print("invalid selction")
