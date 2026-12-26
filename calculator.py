number1 = int(input("Enter number 1:"))
number2 = int(input("Enter number 2:"))
operator = int(input("Enter 1 for + ,2 for -, 3 for *"))

def calculator(number1, number2, operator):
    match operator:
        case 1:
            return number1 + number2
        case 2:
            return number1 - number2
        case 3:
            return number1 * number2

print(calculator(number1, number2, operator))        