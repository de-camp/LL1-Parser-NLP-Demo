ε = 'ε'

TERMINALS = {
    'INT','FLOAT','BOOL','STRINGKW','MAIN',
    'ID','NUM','STRING_LIT',
    'PLUS','MINUS','MULT','DIV',
    'LPAREN','RPAREN','LBRACE','RBRACE',
    'ASSIGN','SEMI','$'
}

TABLE = {}

for t in ('INT','FLOAT','BOOL','STRINGKW','ID','LPAREN','NUM','MAIN','$'):
    TABLE[('S', t)] = ['TopList']

for t in ('INT','FLOAT','BOOL','STRINGKW','ID','LPAREN','NUM','MAIN'):
    TABLE[('TopList', t)] = ['Top','TopList']
TABLE[('TopList', '$')] = [ε]

TABLE[('Top','INT')]      = ['TypeOrMain']
TABLE[('Top','FLOAT')]    = ['Stmt']
TABLE[('Top','BOOL')]     = ['Stmt']
TABLE[('Top','STRINGKW')] = ['Stmt']
TABLE[('Top','ID')]       = ['Stmt']
TABLE[('Top','LPAREN')]   = ['Stmt']
TABLE[('Top','NUM')]      = ['Stmt']
TABLE[('Top','MAIN')]     = ['MainUnit']

TABLE[('TypeOrMain','INT')] = ['INT','TypeOrMainTail']

TABLE[('TypeOrMainTail','MAIN')] = ['MAIN','LPAREN','RPAREN','LBRACE','StmtList','RBRACE']
TABLE[('TypeOrMainTail','ID')]   = ['ID','StmtTail']

TABLE[('MainUnit','MAIN')] = ['MAIN','LPAREN','RPAREN','LBRACE','StmtList','RBRACE']
TABLE[('MainUnit','INT')]  = ['INT','MAIN','LPAREN','RPAREN','LBRACE','StmtList','RBRACE']

for t in ('INT','FLOAT','BOOL','STRINGKW','ID','LPAREN','NUM'):
    TABLE[('StmtList', t)] = ['Stmt','StmtList']
TABLE[('StmtList','RBRACE')] = [ε]

for t in ('INT','FLOAT','BOOL'):
    TABLE[('Stmt', t)] = ['Type','ID','StmtTail']
TABLE[('Stmt','STRINGKW')] = ['Type','ID','StmtTailStr']
TABLE[('Stmt','ID')]       = ['ID','ASSIGN','E','SEMI']
for t in ('LPAREN','NUM'):
    TABLE[('Stmt', t)] = ['E','SEMI']

TABLE[('StmtTail','ASSIGN')] = ['ASSIGN','E','SEMI']
TABLE[('StmtTail','SEMI')]   = ['SEMI']

TABLE[('StmtTailStr','ASSIGN')] = ['ASSIGN','STRING_LIT','SEMI']
TABLE[('StmtTailStr','SEMI')]   = ['SEMI']

TABLE[('Type','INT')]      = ['INT']
TABLE[('Type','FLOAT')]    = ['FLOAT']
TABLE[('Type','BOOL')]     = ['BOOL']
TABLE[('Type','STRINGKW')] = ['STRINGKW']

for t in ('LPAREN','ID','NUM'):
    TABLE[('E', t)] = ['T',"E'"]

TABLE[("E'",'PLUS')]  = ['PLUS','T',"E'"]
TABLE[("E'",'MINUS')] = ['MINUS','T',"E'"]
for t in ('SEMI','RPAREN','RBRACE','$'):
    TABLE[("E'", t)] = [ε]

for t in ('LPAREN','ID','NUM'):
    TABLE[('T', t)] = ['F',"T'"]

TABLE[("T'",'MULT')] = ['MULT','F',"T'"]
TABLE[("T'",'DIV')]  = ['DIV','F',"T'"]
for t in ('PLUS','MINUS','SEMI','RPAREN','RBRACE','$'):
    TABLE[("T'", t)] = [ε]

TABLE[('F','LPAREN')] = ['LPAREN','E','RPAREN']
TABLE[('F','ID')]     = ['ID']
TABLE[('F','NUM')]    = ['NUM']