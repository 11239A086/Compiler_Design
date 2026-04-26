import ply.lex as lex

tokens = ('TEXT',)

def t_TEXT(t):
    r'\S+'
    print(t.value)

t_ignore = ' \t\n'

def t_error(t):
    t.lexer.skip(1)

lexer = lex.lex()
lexer.input("hello world test")

lexer.token()