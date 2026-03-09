def add(a ,b) :
    return a + b 
def subtract(a , b):
    return a - b
def multiply(a , b):
    return a * b 
def divide(a , b):
    return a /b 
num1 = float(input("Enter first number"))
num2 = float(input("Enter second number"))
operation = input ("choose operation (+, -, *, /):")
if operation == "+":
    print("Answer:", add(num1 , num2))
elif operation == "-":
    print("Answer:", subtract(num1 , num2))  
elif operation == "*":  
    print("Answer:", multiply(num1 , num2))   
elif operation == "/":
    print("Answer:", divide(num1 , num2))
else:
    print("Invalid operation")