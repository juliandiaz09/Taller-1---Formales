from automata.fa.dfa import DFA

dfa = DFA(
    states={'q1','q2','q3','q4','q5','q6','q7'},
    input_symbols={'0','1'},
    transitions={
        'q1': {'0':'q1', '1':'q2'},
        'q2': {'0':'q1', '1':'q3'},
        'q3': {'0':'q2', '1':'q4'},
        'q4': {'0':'q3', '1':'q5'},
        'q5': {'0':'q4', '1':'q6'},
        'q6': {'0':'q5', '1':'q7'},
        'q7': {'0':'q7', '1':'q2'},
    },
    initial_state='q1',
    final_states={'q7'}
)

pruebas = [
    "111111",
    "0111111",
    "001111110",
    "10111111",
    "11011111",
    "11101111",
    "11110111",
    "11111011",
    "11111100",
    "0010111111",
    "0001101111100",
    "01010111111000",
    "000111011110",
    "00111111000",
    "0001111110",
    "11111",
    "011111",
    "1011111",
    "1111111",
    "11111101",
    "0011111101",
    "00011011111001",
    "000000",
    "1",
    "111110",
    "00111110",
    "0101010101",
    "000111110111",
    "111110111",
    "111101111"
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
print("Alfabeto permitido: {0,1}")
print("-" * 50)

print("Autómata cargado con alfabeto {0,1}. Escribe 'salir' para terminar.\n")

while True:
    cadena = input("Ingresa la palabra a validar: ")
    if cadena.lower() == "salir":
        print("Programa finalizado.")
        break

    try:
        if dfa.accepts_input(cadena):  
            print(f"La palabra a validar '{cadena}' es ACEPTADA.\n")
        else:
            print(f"La palabra a validar '{cadena}' es RECHAZADA.\n")
    except Exception as e:
        print(f"Error: {e}. Verifica que solo uses símbolos (0,1)\n")

