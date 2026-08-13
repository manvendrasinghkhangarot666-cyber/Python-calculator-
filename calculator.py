continue_calculation = "y"
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mult(a,b):
    return a*b
def divi(a,b):
    return a/b
while continue_calculation=="y":
    num1=int(input("first number:"))
    num2=int(input("second number:"))
    symbols=input("choose +,-,/,*:")

    if symbols == "+": 
        print(add(num1,num2))  
    elif symbols =="-":
        print(sub(num1,num2))
    elif symbols == "/":
        print(divi(num1,num2))
    elif symbols == "*":
        print(mult(num1,num2))
    
    else:
        print("invalid credentials")
               
continue_calculation=input("do you want to continue?(y/n):")                   
            
    