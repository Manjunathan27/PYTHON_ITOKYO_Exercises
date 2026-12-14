operator=input()
match(operator):
    case "+":
        number1=int(input())
        number2=int(input())
        print(number1+number2)
    case "-":
        number1=int(input())
        number2=int(input())
        print(number1-number2)
    case "*":
        number1=int(input())
        number2=int(input())
        print(number1*number2)
    case "/":
        number1=int(input())
        number2=int(input())
        if(number2==0):
            print("Cannot divide by Zero")
    case "%":
        number1=int(input())
        number2=int(input())
        if(number2==0):
            print("Cannot divide by Zero")
    case _:
        print("Invalid Operator")