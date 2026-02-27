import re

# Definición de patrones (expresiones regulares)
TOKEN_SPECIFICATION = [
    ('NUMBER',      r'\d+(\.\d+)?'),     # Para numero entero o decimale
    ('ID',          r'[A-Za-z_]\w*'),    # Para identificadores (Ejemplo: x, edad)
    ('ASSIGN',      r'='),               # Al encontrar = 
    ('PLUS',        r'\+'),              # Al encontrar +
    ('END',         r';'),               # AL encontrar ;
    ('LPAREN',      r'\('),              # Al encontrar (
    ('RPAREN',      r'\)'),              # Al encontrar )
    ('SKIP',        r'[ \t\n]+'),        # Para espacios y saltos de línea
    ('MISMATCH',    r'.'),               # Para cualquier otro carácter
]

# Palabras reservadas
KEYWORDS = {'int', 'float'}

def remove_comments(code):
    # Elimina comentarios de una sola linea
    code = re.sub(r'//.*', '', code)
    # Elimina comentarios de varias lineas
    code = re.sub(r'/\*.*?\*/', '', code, flags=re.DOTALL)
    return code
# Esta funcion es para ignorar comentaeios
def lexer(code):
    code = remove_comments(code)
    
    tok_regex = '|'.join(f'(?P<{name}>{pattern})'
                         for name, pattern in TOKEN_SPECIFICATION)
    
    tokens = []
    
# Bucle que separa los lexemas
    for mo in re.finditer(tok_regex, code):
        kind = mo.lastgroup
        value = mo.group()

        if kind == 'NUMBER':
            token = 'NUMERO'
        elif kind == 'ID':
            if value in KEYWORDS:
                token = 'PALABRA_RESERVADA'
            else:
                token = 'IDENTIFICADOR'
        elif kind == 'ASSIGN':
            token = 'ASIGNACION'
        elif kind == 'PLUS':
            token = 'SUMA'
        elif kind == 'END':
            token = 'PUNTO_Y_COMA'
        elif kind == 'SKIP':
            continue
        elif kind == 'MISMATCH':
            raise RuntimeError(f'Carácter inesperado: {value}')
        else:
            token = kind

# Crea la lista para la tabla de los lexemas
        tokens.append((value, token))  

    return tokens

#Prueba
code = """
int x = 10;   // variable entera
float y = 3.14;
/* comentario
   multilinea */
x = x + y;
"""

resultado = lexer(code)

print("Tabla Lexema -> Token\n")
for lexema, token in resultado:
    print(f"{lexema:10} -> {token}")
