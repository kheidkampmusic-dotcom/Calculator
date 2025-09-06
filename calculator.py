def main():
  
    isVaildNumber = False
    #loop beginning by asking the user for two numbers and checking the validity of them
    while isVaildNumber == False:
        try:
            firstNumber = int(input("Insert First Number: "))
            secondNumber = int(input("Insert Second Number: "))
        except:
            print("Not a vaild number! Try again!")
        #if numbers are valid, the user is asked for the desired operator and math is performed     
        else:
            isVaildNumber = True
            operator = input("Operator Symbol(+, -, x, /): ")
            if operator == "+":
                Addition(firstNumber, secondNumber)
            elif operator == "-":
                Subtraction(firstNumber, secondNumber)
            elif operator == "x":
                Multiplication(firstNumber, secondNumber)
            elif operator == "/":
                Division(firstNumber, secondNumber)
            else:
                print("Not Vaild!")
            #user is asked if they would like to continue or not
            reset = input("Perform another operation?(yes or no): ")
            if reset == "yes":
                isVaildNumber = False
            else:
                print("Thank you!")

def Addition(num1, num2):
    print(num1 + num2)

def Subtraction(num1, num2):
    print(num1 - num2)

def Multiplication(num1, num2):
    print(num1 * num2)
    
def Division(num1, num2):
    print(num1 / num2)

if __name__ == "__main__":
    main()