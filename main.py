import math

choice = input("Enter which mathametical operation do you want to perform: ")

if choice == "add":
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))
    result = num1 + num2
    print("The sum of",num1,"and",num2,"is",result)

elif choice == "sub" or choice == "subtract":
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))
    result = num1 - num2
    print("The diffrence of",num1,"and",num2,"is",result)

elif choice == "multiply":
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))
    result = num1 * num2
    print("The product of",num1,"and",num2,"is",result)

elif choice == "div" or choice == "divide":
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))
    result = num1 / num2
    print("The quoitent of",num1,"and",num2,"is",result)

elif choice == "sqrt":
    num = int(input("Enter a number: "))
    result = math.sqrt(num)
    print("The square root of",num,"is",result)

elif choice == "power" or choice == "exponent":
    base = int(input("Enter a base: "))
    power = int(input("Enter a power: "))
    result = math.pow(base,power)
    print("The result is",result)

elif choice == "ceil":
    num = int(input("Enter a number: "))
    result = math.ceil(num)
    print(result)

elif choice == "floor":
    num = int(input("Enter a number: "))
    result = math.floor(num)
    print(result)

else:
    print("Invalid Choice!")