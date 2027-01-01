# python project (CALCULATOR) with Recursion

import os 
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multi(a,b):
    return a*b
def div(a,b):
    return a/b

calculate = {
    "+":add,
    "-":sub,
    "*":multi,
    "/":div
}
def calculator():
    num1 = float(input("enter the first number"))
    for symbol in calculate:
        print(symbol)
    continue_flag = True
    while continue_flag:    
        operation = input("Pick an operation: ")
        nextNum = float(input("enter the next number"))
        calculator_function = calculate[operation]
        result = calculator_function(num1,nextNum)
        print(f"{num1} {operation} {nextNum} = {result} ")

        should_continue=input(f"enter 'Y' to continue calculation with {result} or 'n' to start a new calculation and X to exit").lower()
        if should_continue == 'y':
            num1 = result
        elif should_continue =='n':
            continue_flag=False
            os.system('cls')
            calculator()#Recurssion
        else: 
            continue_flag=False
            print("Bye")
calculator()