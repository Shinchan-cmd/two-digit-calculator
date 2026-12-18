print("Welcome to the two digit calculator program!")

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
Multiply = a*b
Divide = a/b
Sum = a+b
Difference = a-b

g = input("Enter the operation you want to perform (add, multiply, divide, subtract): ")

if g == "add":
    print("The sum is:", Sum)
elif g == "multiply":
    print("The product is:", Multiply)
elif g == "divide":
    print("The quotient is:", Divide)
elif g == "subtract":
    if a > b:
        print("The difference is:", Difference)
    elif b > a:
        print("The difference is:", -Difference)
    else:
        print("The difference is:", Difference)
else:
    print("Invalid operation")
