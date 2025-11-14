import ply.lex as lex

tokens = (
    'INT','FLOAT','BOOL','STRINGKW','TRUE','FALSE',
    'MAIN',               
    'ID','NUM','STRING_LIT',
    'PLUS','MINUS','MULT','DIV',
    'LPAREN','RPAREN','LBRACE','RBRACE',
    'ASSIGN','SEMI',
)

reserved = {
    'int':'INT','float':'FLOAT','bool':'BOOL','string':'STRINGKW',
    'true':'TRUE','false':'FALSE','main':'MAIN'
}

t_PLUS   = r'\+'
t_MINUS  = r'-'
t_MULT   = r'\*'
t_DIV    = r'/'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACE = r'\{'
t_RBRACE = r'\}'
t_ASSIGN = r'='
t_SEMI   = r';'

def t_STRING_LIT(t):
    r'"([^"\\]|\\.)*"'
    return t

def t_NUM(t):
    r'((\d+\.\d+)|(\d+))'
    return t

def t_ID(t):
    r'[A-Za-z_][A-Za-z_0-9]*'
    t.type = reserved.get(t.value,'ID')
    return t

t_ignore = ' \t\r'

def t_COMMENT_LINE(t):
    r'//[^\n]*'
    pass

def t_COMMENT_BLOCK(t):
    r'/\*([^*]|\*+[^*/])*\*+/'
    pass

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    raise SyntaxError(f"Ilegal '{t.value[0]}' en línea {t.lexer.lineno}")

def build_lexer():
    return lex.lex()

def tokenize(text):
    lx = build_lexer()
    lx.input(text)
    out=[]
    while True:
        tok = lx.token()
        if not tok:
            break
        out.append(tok)
    return out
