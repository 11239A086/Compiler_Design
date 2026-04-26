import ply.lex as lex

tokens = ('VOWEL','CONSONANT')

def t_VOWEL(t):
    r'[aeiouAEIOU]'
    return t

def t_CONSONANT(t):
    r'[a-zA-Z]'
    return t

t_ignore = ' \t\n'

def t_error(t):
    t.lexer.skip(1)

lexer = lex.lex()
lexer.input("hello")

for tok in lexer:
    print(tok)