def infix_to_prefix(expr):
    expr = expr[::-1]
    expr = expr.replace('(',')').replace(')','(')

    def postfix(e):
        stack = []
        out = ""
        for ch in e:
            if ch.isalnum():
                out += ch
            else:
                while stack and stack[-1] != '(':
                    out += stack.pop()
                stack.append(ch)
        while stack:
            out += stack.pop()
        return out

    return postfix(expr)[::-1]

print(infix_to_prefix("a+b*c"))