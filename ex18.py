import ply.lex as lex
import ply.yacc as yacc

tokens = ('NUMBER',)

literals = ['+','*']

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

t_ignore = ' \t'

def t_error(t):
    t.lexer.skip(1)

lexer = lex.lex()

def p_expr(p):
    '''expr : expr '+' expr
            | expr '*' expr'''
    if p[2] == '+':
        p[0] = p[1] + p[3]
    else:
        p[0] = p[1] * p[3]

def p_expr_num(p):
    'expr : NUMBER'
    p[0] = p[1]

def p_error(p):
    print("Error")

parser = yacc.yacc()

print(parser.parse("2+3*4"))