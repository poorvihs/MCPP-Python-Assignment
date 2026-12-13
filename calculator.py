def add(a,b):
    return (a+b)
def sub(a,b):
    return (a-b)
def multiply(a,b):
    return (a*b)
def divide(a,b):
    if b==0:
        print("Cannot divide by zero")
    else:
        print("Result:",a/b)
while True:
    print("\n     SIMPLE CALCULATOR       ")
    print("1. ADDITION")
    print("2. SUBTRACTION")
    print("3. MULTIPLICATION")
    print("4. DIVISION")
    print("5. EXIT")
    choice=int(input("Enter the choice:"))
    if choice == 5:
        print("Exiting calculator")
        break
    if choice >= 1 and choice <= 4:
        num1=float(input("Enter the first number:"))
        num2=float(input("Enter the second number:"))
        if  choice == 1:
            print("Sum=",add(num1,num2))
        elif choice == 2:
            print("Difference=",sub(num1,num2))
        elif choice == 3:
            print("Multiplied value=",multiply(num1,num2))
        elif choice == 4:
            divide(num1,num2)
    else:
        print("Invalid choice, please try again")
    