import art
def add(n1, n2):
    return n1 + n2
def subtract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return n1/n2

operations={"+":add,"-":subtract,"*":multiply,"/":divide}

# print(operations["*"](4,8))
def calculator():
    print(art.logo)
    should_continue=True
    num1=float(input("What is your first number? "))

    while should_continue:
        for symbol in operations:
            print(symbol)

        operation_symbol = input("Pick an operation: ")
        num2=float(input("What is your second number? "))
        answer=operations[operation_symbol](num1,num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")

        choice=input(f"Type 'yes' to continue with {answer} or Type 'no' to start new calculation: ").lower()

        if choice=="yes":
            num1=answer
        else:
            should_continue=False
            print("\n"*20)
            calculator()

calculator()


