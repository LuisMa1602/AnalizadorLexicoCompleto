import re

# Diccionario de palabras reservadas y sus códigos
PALABRAS_RESERVADAS = {
    "if": 19,
    "while": 20,
    "return": 21,
    "else": 22,
    "int": 4,
    "float": 4
}

# Operadores y símbolos con sus códigos
OPERADORES = {
    "+": (5, "opSuma"),
    "-": (5, "opSuma"),
    "*": (6, "opMul"),
    "/": (6, "opMul"),
    "=": (18, "opAsignacion"),
    "==": (11, "opIgualdad"),
    "!=": (11, "opIgualdad"),
    "<": (7, "opRelac"),
    "<=": (7, "opRelac"),
    ">": (7, "opRelac"),
    ">=": (7, "opRelac"),
    "&&": (9, "opAnd"),
    "||": (8, "opOr"),
    "!": (10, "opNot"),
    ";": (12, "puntoComa"),
    ",": (13, "coma"),
    "(": (14, "parenIzq"),
    ")": (15, "parenDer"),
    "{": (16, "llaveIzq"),
    "}": (17, "llaveDer")
}

# Expresiones regulares para patrones
patrones = {
    "real": re.compile(r"^\d+\.\d+$"),
    "entero": re.compile(r"^\d+$"),
    "identificador": re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*$")
}

def get_token_type(token):
    # Palabras reservadas
    if token in PALABRAS_RESERVADAS:
        return ("palabra reservada", PALABRAS_RESERVADAS[token])
    
    # Operadores y símbolos
    if token in OPERADORES:
        return (OPERADORES[token][1], OPERADORES[token][0])
    
    # Números reales
    if patrones["real"].match(token):
        return ("real", 2)
    
    # Números enteros
    if patrones["entero"].match(token):
        return ("entero", 1)
    
    # Identificadores
    if patrones["identificador"].match(token):
        return ("identificador", 0)
    
    # Si no coincide con nada
    return ("desconocido", -1)

def tokenize(codigo):
    # Tokenización básica usando split y preservando operadores
    # Dividimos con regex para separar símbolos
    tokens = re.findall(r"==|!=|<=|>=|&&|\|\||[a-zA-Z_]\w*|\d+\.\d+|\d+|[+\-*/=(){};,<>!]", codigo)
    
    resultado = []
    for token in tokens:
        tipo, codigo_tipo = get_token_type(token)
        resultado.append((token, tipo, codigo_tipo))
    return resultado

# Ejemplo de uso:
codigo = "if x == 10 { y = 1.5; } else return y"
tokens = tokenize(codigo)
for t in tokens:
    print(f"Token: {t[0]} | Tipo: {t[1]} | Código: {t[2]}")
