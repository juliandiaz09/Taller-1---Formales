from automata.fa.dfa import DFA
# ================================
# AFD 3 — Códigos de longitud 6 (A..Z, 0..9)
# Forma: L = { w in Σ^6 | w1,w2 ∈ A; w3,w4,w5 ∈ B sin '00'; w6 ∈ A }.
# Estados: q0..q8 ; inicial q0 ; final {q7}; q8 pozo.  :contentReference[oaicite:4]{index=4}
# Tabla (colapsada por clases): [A–Z], [0], [1–9].
# ================================
import string

A = {chr(c) for c in range(ord('A'), ord('Z') + 1)}
B = {chr(c) for c in range(ord('0'), ord('9') + 1)}                 
SIGMA = A | B


dfa = DFA(
    states={'q0','q1','q2','q3','q4','q5','q6', 'q7', 'q8', 'q9'},
    input_symbols= SIGMA,
    transitions={
        'q0': {
            **{ch: 'q1'  for ch in A},
            **{ch: 'q9' for ch in B },
        },
        'q1': {
            **{ch: 'q2'  for ch in A},
            **{ch: 'q9' for ch in B },
        },
        'q2': {
            **{ch: 'q3' for ch in (B - {'0'})},
            '0':'q4',
            **{ch: 'q9' for ch in A },
        },
        'q3': {
            **{ch: 'q5' for ch in (B - {'0'})},
            '0':'q8',
            **{ch: 'q9' for ch in A },
        },
        'q4': {
            **{ch: 'q5' for ch in (B - {'0'})},
            '0':'q9',
            **{ch: 'q9' for ch in A},
        },
        'q5': {
            **{ch: 'q6' for ch in B},
            **{ch: 'q9' for ch in A},
        },
        'q6': {
            **{ch: 'q7' for ch in A},
            **{ch: 'q9' for ch in B},
        },
        'q7': {
            **{ch: 'q9' for ch in SIGMA},
        },
        'q8': {
            **{ch: 'q6' for ch in (B - {'0'})},
            '0':'q9',
            **{ch: 'q9' for ch in A},
        },
        'q9': {
            **{ch: 'q9' for ch in SIGMA},
        },
    },
    initial_state='q0',
    final_states={'q7'}
)

pruebas = [
    "AB102C",
    "CD909E",
    "EF230G",
    "GH707H",
    "IJ818K",
    "KL292L",
    "MN565N",
    "OP131Q",
    "QR404S",
    "ST676U",
    "UV343V",
    "WX989Y",
    "YZ121Z",
    "ZA808B",
    "BC757D",
    "AA100B",
    "ZZ001A",
    "LM007K",
    "AB12C3",
    "A1123B",
    "ABC12D",
    "AB12345",
    "12A34B",
    "CD200D",
    "EF900G",
    "JKABCL",
    "MN12OP",
    "QR78ST",
    "ST001U",
    "UVA12W"
]


print("=" * 60)
print("PRUEBAS AUTOMÁTICAS DEL AUTÓMATA")
print("=" * 60)
print(f"{'CADENA':<15} {'ESTADO':<8}")
print("-" * 40)

for prueba in pruebas:
    try:
        if dfa.accepts_input(prueba):
            estado = "ACEPTADA"
        else:
            estado = "RECHAZADA"
    except:
        resultado = "ERROR"
    
    print(f"{prueba:<15} {estado:<8}")

print("=" * 60)
print("\nMODALIDAD MANUAL - Escribe 'salir' para terminar")
print("Alfabeto permitido: {a,b}")
print("-" * 50)

print("Autómata cargado con alfabeto {A..Z, 0..9,}. Escribe 'salir' para terminar.\n")

while True:
    cadena = input("Ingresa el código POS a validar: ")
    if cadena.lower() == "salir":
        print("Programa finalizado.")
        break

    try:
        if dfa.accepts_input(cadena):  
            print(f"El código '{cadena}' es ACEPTADA.\n")
        else:
            print(f"El código '{cadena}' es RECHAZADA.\n")
    except Exception as e:
        print(f"Error: {e}. Verifica que solo uses símbolos (A..Z, 0..9,)\n")
