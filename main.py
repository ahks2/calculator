calculator_logo = ''' 
┌───────┐
│  0.00 │
├──┬──┬──┤
│7 │8 │9 │
│4 │5 │6 │
│1 │2 │3 │
│0 │. │= │
└──┴──┴──┘
'''





def add(n1,n2):
    return n1+n2
def subtract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return int(n1/n2)

operations = {
    "+" : add ,
    "-" : subtract ,
    "*" : multiply , 
    "/" : divide
}
def calculator():
    print(calculator_logo)
    n1 = float(input("Whats the first number?: "))
    # while type(n1} != float: 
    #     n1 = input("Invalid Number, Try again!: ")
    n2 = float(input("Whats the second number?: "))
    # while n2 != float : 
    #     n2 = input("Invalid number, Try again!: ")
    for op in operations : 
        print(op)

    user_operation = input("which operation are you going to use? ")
    while user_operation not in ("+", "-", "*", "/") : 
        user_operation = input("Invalid operation, Try again!: ")
    answer = operations[user_operation](n1,n2)
    print(f"{n1} {user_operation} {n2} = {answer}")

    next_operation = input(f"type 'y' to continue calculating with {answer}, type 'n' to exit , 'a' to start again: ").lower()
    while next_operation == "y" :
        new_user_operation = input("which operation are you going to use next? ")
        new_n = int(input("Whats the next  number?: "))
        new_answer = operations[new_user_operation](answer,new_n)
        print(f"{answer} {new_user_operation} {new_n} = {new_answer}")
        answer = new_answer
        next_operation = input(f"type 'y' to continue calculating with {new_answer}, or type 'n' to exit, 'a' to start again: ").lower()
    else : 
        if next_operation == "a" : 
            calculator()
        else : 
            print("goodbye")

calculator()
