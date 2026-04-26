operators = ['+', '-', '*', '/', '=', '==']

expr = input("Enter expression: ")
tokens = expr.split()

for token in tokens:
    if token in operators:
        print(token, "is operator")
    else:
        print("Not a operator")