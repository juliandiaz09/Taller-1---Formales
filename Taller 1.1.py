from automata.fa.dfa import DFA

dfa = DFA(
    states={'q0','q1','q2','q3','q4','q5','q6'},
    input_symbols={'a','b'},
    transitions={
        'q0': {'a':'q2', 'b':'q1'},
        'q1': {'a':'q2', 'b':'q3'},  
        'q2': {'a':'q4', 'b':'q5'},
        'q3': {'a':'q3', 'b':'q3'}, 
        'q4': {'a':'q4', 'b':'q5'},
        'q5': {'a':'q6', 'b':'q3'}, 
        'q6': {'a':'q6', 'b':'q5'},
    },
    initial_state='q0',
    final_states={'q4','q6'}
)

pruebas = [
    "aa",
    "aba",
    "abaa",
    "abab",
    "aaba",
    "baaa",
    "baba",
    "ababa",
    "aaa",
    "ba",
    "abba",
    "bab",
    "bbb",
    "bb",
    "abbaa",
    "bbaa",
    "a",
    "b",
    "ab",
    "abb",
    "babba",
    "baabba",
    "baaba",
    "abbb",
    "baa",
    "ababaa",
    "abaaba",
    "aabaa",
    "abaaaba",
    "baab"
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


print("Autómata cargado con alfabeto {a,b}. Escribe 'salir' para terminar.\n")

while True:
    cadena = input("Ingresa la palabra a validar: ")
    if cadena.lower() == "salir":
        print("Programa finalizado.")
        break

    try:
        if dfa.accepts_input(cadena):  
            print(f"La palabra '{cadena}' es ACEPTADA.\n")
        else:
            print(f"La palabra '{cadena}' es RECHAZADA.\n")
    except Exception as e:
        print(f"Error: {e}. Verifica que solo uses símbolos (a,b)\n")

