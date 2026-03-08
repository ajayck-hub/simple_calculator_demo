# Define function for addition
def add(x, y):
    return x + y
# Define function for substraction
def substract(x, y):
    return x - y
# Define function for Multiplication
def multiply(x, y):
    return x * y
# Define function for division
def divide(x, y):
    if x == 0 or y == 0:
        return "Error, Division by zero not allowed!"
    else:
        return x / y

def calculator():
    print("Select operation: ")
    print("1. Add")
    print("2. Substract")
    print("3. Mutiply")
    print("4. Divide")

    while True:
        #Take input from user
        choice = input("Enter choice 1/2/3/4: ")
        #Check wether the choice is among the 4
        if choice in ['1', '2', '3', '4']:
            num1 = float(input("Enter first number "))
            num2 = float(input("Enter second number "))

            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")
            if choice == '2':
                print(f"{num1} - {num2} = {substract(num1, num2)}")
            if choice == '3':
                print(f"{num1} * {num2} = {multiply(num1, num2)}")
            if choice == '4':
                print(f"{num1} / {num2} = {divide(num1, num2)}")
        #Option to exit the loop
        next_calculation = input("Do you want to perofrm another calculation? (yes/no): ")
        if next_calculation.lower() != 'yes':
            break
    print("Exiting calculator. Good Bye!")
#call the calculator function
calculator()







