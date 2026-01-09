def add(num1,num2):
    return num1 + num2

def subtract(num1,num2):
    return num1 - num2

def multiplication(num1,num2):
    return num1 * num2

def division(num1,num2):
    return num1 / num2

    print("Please select a option:\n"
        "1.Add\n"\
        "2.subtract \n"\
        "3.Multiply \n"\
        "4.division \n")

select = int(input("Enter the number between 1, 2, 3, 4 : "))
num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))

if select == 1:
    print(num1,"+",num2,"=",add(num1,num2))
elif select == 2:
    print(num1,"-",num2,"=",subtract(num1,num2))
elif select == 3:
    print(num1,"*",num2,"=",multiplication(num1,num2))
elif select == 4:
    print(num1,"/",num2,"=",division(num1,num2))
else:
    print("Invalid Input")