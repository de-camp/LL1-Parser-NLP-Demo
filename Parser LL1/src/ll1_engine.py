class ParseError(Exception):
    pass

class LL1Parser:
    def __init__(self, table, start_symbol='S', terminals=None, epsilon='ε'):
        self.table = table
        self.start = start_symbol
        self.epsilon = epsilon
        self.terminals = set(terminals) if terminals else set()

    def parse(self, tokens):
        eof_tok = type('T', (), {'type':'$', 'value':None,
                                 'lineno': (tokens[-1].lineno if tokens else 1)})()
        stream = list(tokens) + [eof_tok]
        stack = ['$', self.start]
        i = 0

        while stack:
            top = stack.pop()
            look = stream[i].type

            if top == '$' and look == '$':
                return True

            if top in self.terminals or top == '$':
                if top == look:
                    i += 1
                else:
                    raise self._mismatch_error(top, stream[i])
                continue

            if top == self.epsilon:
                continue

            prod = self.table.get((top, look))
            if prod is None:
                expected = self._expected_terminals_for(top)
                raise self._predict_error(top, stream[i], expected)

            for sym in reversed(prod):
                if sym != self.epsilon:
                    stack.append(sym)

        raise ParseError("Análisis incompleto")

    def _mismatch_error(self, expected, tok):
        return ParseError(f"Error de coincidencia: esperaba {expected}, encontré {tok.type} en línea {getattr(tok,'lineno','?')}.")

    def _predict_error(self, nonterm, tok, expected):
        hint = f"Esperaba: {', '.join(sorted(expected))}" if expected else "Sin producción válida"
        return ParseError(f"Error sintáctico con lookahead {tok.type} (línea {getattr(tok,'lineno','?')}), en {nonterm}. {hint}")

    def _expected_terminals_for(self, nonterm):
        return {t for (A,t),_ in self.table.items() if A == nonterm}
