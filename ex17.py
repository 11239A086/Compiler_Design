import ply.lex as lex

tokens = ('NUMBER','WORD','OP')

t_OP = r'[\+\-\*/=]'

def t_NUMBER(t):
    r'\d+'
    return t

def t_WORD(t):
    r'[a-zA-Z]+'
    return t

t_ignore = ' \t\n'

def t_error(t):
    t.lexer.skip(1)

lexer = lex.lex()

data = "a = b + 10"
lexer.input(data)

for tok in lexer:
    print(tok)