# num = int(input("Enter the number:"))
# temp = num
# sum = 0
#
# while num > 0:
#     rem =  num % 10
#     sum = rem + sum * 10
#     num = num // 10
#
# if temp == sum:
#     print("palindrome number")
# else:
#     print(" not a palindrome number")


# num = int(input("Enter the number to calculate palindrome or not"))
# temp = num
# sum = 0
#
# while num > 0:
#     rem = num % 10
#     sum = rem+sum*10
#     num = num//10
#
# if temp == sum:
#     print("Palindrome number")
# else:
#     print("Not Palindrome")

# number = int(input("Enter the number to check palindrome or not:"))
# temp = number
# sum = 0
#
# while number > 0:
#     rem = number % 10
#     sum = rem+sum*10
#     number = number//10
#
# if temp == sum:
#     print(f"{temp} is a palindrome number.")
# else:
#     print(f"{temp} is not a palindrome number.")

num = int(input("Enter the number to check palindrome or not:"))
sum = 0
temp = num
while num > 0:
    rem = num % 10
    sum = rem+(sum * 10)
    num = num // 10
if temp == sum:
    print(f"{temp} is a palindrome number.")
else:
    print(f"{temp} is not a palindrome number.")

