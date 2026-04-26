import ply.lex as lex

tokens = ('NUMBER',)

def t_NUMBER(t):
    r'\d+'
    num = int(t.value)
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")
    return t

t_ignore = ' \t'

def t_error(t):
    t.lexer.skip(1)

lexer = lex.lex()
lexer.input("25")

lexer.token()