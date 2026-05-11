#calculator app
def calculation(x, y, operator):
    match operator:
        case '+':
            return x + y
        case '-':
            return x - y
        case '*':
            return x * y
        case '/':
            if y == 0:
                return 'Division by zero is not allowed'
            else:
                return x / y
        case _:
            return 'Invalid operation'

while True:
    try:

        x = float(input('Enter your 1st digit: '))
        y = float(input('Enter your 2nd digit: '))
        operation = input('Enter operator (+, -, *, /): ')

        result = calculation(x, y, operation)

        #here invalid operation handled separately
        if result == 'Invalid operation':
            print(result)
        else:
            print('Result of', x, operation, y, 'is', result)

    except ValueError:
        print('Invalid input, Please enter numeric values only.')

    option = input('Do you want to continue ? (yes/no): ').lower()
    if option == 'no':
        print('Calculator closed...')
        break

