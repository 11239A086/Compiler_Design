stack = []
input_str = list("id+id")

print("Stack\tInput")
while input_str:
    stack.append(input_str.pop(0))
    print(stack, input_str)

    if stack[-2:] == ['i','d']:
        stack = stack[:-2]
        stack.append('E')

print("Final Stack:", stack)