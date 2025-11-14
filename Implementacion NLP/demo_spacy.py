import spacy

# Cargar modelo de español
nlp = spacy.load("es_core_news_sm")

# Función para imprimir tokens y análisis POS/Dependencias
def imprimir_tokens(doc):
    print("\nTokens y análisis POS/Dependencias:")
    print("-" * 100)
    for token in doc:
        print(f"{token.text:10} {token.pos_:10} {token.dep_:10} {token.lemma_:10} {str(token.morph)}")

# Función para validar gramaticalmente una oración y mostrar errores
def validar_oraciones(doc):
    for sent in doc.sents:
        errores = []

        # Concordancia sujeto-verbo
        raices = [t for t in sent if t.dep_ == "ROOT" and t.pos_ == "VERB"]
        if raices:
            verbo = raices[0]
            sujetos = [tok for tok in verbo.lefts if tok.dep_ in ["nsubj", "nsubj:pass"]]
            for subj in sujetos:
                subj_number = subj.morph.get("Number")
                verbo_number = verbo.morph.get("Number")
                # Sujeto compuesto
                if len(list(subj.conjuncts)) > 0:
                    subj_number = ["Plur"]
                if subj_number and verbo_number and subj_number != verbo_number:
                    errores.append(f"Sujeto '{subj.text}' y verbo '{verbo.text}' no concuerdan en número.")

        # Puntuación mal ubicada
        for i, token in enumerate(sent[:-1]):
            if token.pos_ == "PUNCT" and token.text in [",", ":",";"]:
                if i == 0:
                    errores.append(f"Puntuación '{token.text}' al inicio de la oración.")
                elif sent[i+1].pos_ == "PUNCT":
                    errores.append(f"Puntuación '{token.text}' seguida de '{sent[i+1].text}'.")

        # Concordancia artículo-sustantivo
        for token in sent:
            if token.pos_ == "DET" and token.head.pos_ == "NOUN":
                det_number = token.morph.get("Number")
                noun_number = token.head.morph.get("Number")
                if det_number and noun_number and det_number != noun_number:
                    errores.append(f"Artículo '{token.text}' y sustantivo '{token.head.text}' no concuerdan en número.")

        # Infinitivo inmediatamente tras DET, NOUN o PROPN
        for i, token in enumerate(sent):
            if token.pos_ == "VERB" and token.morph.get("VerbForm") == ["Inf"]:
                if i > 0 and sent[i-1].pos_ in ["DET", "NOUN", "PROPN"]:
                    errores.append(f"Infinitivo '{token.text}' mal ubicado tras '{sent[i-1].text}'.")

        # Mostrar resultados
        print(f"\nOración: {sent.text}")
        if errores:
            for e in errores:
                print(f"[Posible error: {e}]")
        else:
            print("[La oración parece estar correcta.]")

# Leer sentencias de codigo expresadas en lenguaje natural desde archivo .txt
with open("sentencias_input.txt", "r", encoding="utf-8") as f:
    sentencias = f.read()

# Leer frases cotidianas expresadas en lenguaje natural desde archivo .txt
with open("frases_input.txt", "r", encoding="utf-8") as f:
    frases = f.read()

# Crear objetos spaCy con tokens, POS y dependencias 
doc_sentencias = nlp(sentencias)
doc_frases = nlp(frases)

# Imprimir tokens y análisis de sentencias
imprimir_tokens(doc_sentencias)
# Validar oraciones de sentencias
validar_oraciones(doc_sentencias)

# Imprimir tokens y análisis de frases
imprimir_tokens(doc_frases)
# Validar oraciones de frases
validar_oraciones(doc_frases)
