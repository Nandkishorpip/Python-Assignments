# num = int(input("Enter the number = "))
# factorial=1
#
# if num < 0:
#     print("Do not calculate the factorial of negative numbr")
# elif num == 0:
#     print("factorial of 0 is 1")
# else:
#     for i in range(1,num+1):
#         factorial=factorial*i
#     print(factorial)


# num = int(input("Enter the number to calculate the factorial of given number:"))
# factorial = 1
# if num < 0:
#     print("Sorry, Do not calculate the factorial of negative number.")
# elif num == 0:
#     print("factorial of 0 is 1.")
# else:
#     for i in range(1,num+1):
#         factorial = factorial * i
#     print(f"factorial of given number {num} is:",factorial)

num = int(input("Enter the number to check factorial of a given number:"))
factorial = 1
if num < 0:
    print("Do not calculate the factorial of a negative number.")
elif num == 0:
    print("Factorial of 0 is 1.")
else:
    for i in range(1,num+1):
        factorial = factorial*i
    print(f"factorial of given number {num} is",factorial)