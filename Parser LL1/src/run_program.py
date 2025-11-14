import sys
from lexer import tokenize
from ll1_engine import LL1Parser
from tables.table_program import TABLE, TERMINALS

def main(path):
    code = open(path,'r',encoding='utf-8').read()
    toks = tokenize(code)
    parser = LL1Parser(TABLE, start_symbol='S', terminals=TERMINALS)
    try:
        parser.parse(toks)
        print("Sintaxis correcta.")
    except Exception as e:
        print("Error sintáctico:", e)
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv)!=2:
        print("Uso: python -m src.run_program ruta/al/archivo.cpp")
        sys.exit(2)
    main(sys.argv[1])
