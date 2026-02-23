STATE = [
    "q0", #APAGADO
    "q1", #ENCENDIDO
    "q2", #EN MARCHA
    "q3",  #CERRADO
    "ERROR"
]

initialState = STATE[0]
accepting_state = STATE[3] 
errorState = STATE[4]


transitionTable = {
    "q0": {
        '1': "q1",#START ENCIENDE EL COCHE
        '2': "q3" #AQUI NOS SALIMOS Y LO CERRAMOS
    },
    "q1": {
        '3': "q2", #ACELERAR HACE QUE EL COCHE SE MUEVA
        '4': "q0"  #APAGAR EL COCHE LO PONE EN SU ESTADO INICIAL
    },
    "q2": {
        '5': "q1", #FRENAR HACE QUE EL COCHE SE DETENGA PERO SIGUE ENCENDIDO
    },
    "q3": {
        '6': "q0", #ABRIR EL COCHE LO PONE EN SU ESTADO INICIAL
    },
    "ERROR": {
        #CUALQUIER ENTRADA QUE NO SEA ENTRE LOS NUMEROS 1-6 ES INVÁLIDA
    }
}

state_actions = {
    'q0': "APAGADO (OFF)", 
    'q1': "MOTOR ENCENDIDO (ON)", 
    'q2': "EN MOVIMIENTO (RUNNING)", 
    'q3': "BLOQUEADO Y CERRADO (CLOSED)",
    'ERROR': "ESTADO DE ERROR"
}

input_descriptions = {
    '1': "Arrancar motor (ON)",
    '2': "Cerrar y bloquear coche (CLOSE)",
    '3': "Acelerar (RUNNING)",
    '4': "Apagar motor (OFF)",
    '5': "Frenar totalmente (BRAKE)",
    '6': "Abrir coche (OPEN)"
}


def returnNextState(state, user_input):
    state_transitions = transitionTable.get(state, {})
    # Si la entrada existe en ese estado devolvemos el siguiente estado
    if user_input in state_transitions:
        return state_transitions[user_input]
    # Si no caemos en el estado de error
    return errorState

current_state = initialState

print("--- SIMULADOR DE ESTADOS DE UN COCHE (AUTÓMATA FINITO) ---")
print("\n--- José Enrique Sánchez Romero - 2411124027 ---")

while True:
    estado_actual = state_actions.get(current_state, current_state)
    print(f"\n========================================")
    print(f"  ESTADO ACTUAL: {estado_actual}")
    print(f"========================================")
    options = transitionTable.get(current_state, {})
    
    if current_state == "ERROR":
        print("ERROR")
        break

    print("Opciones disponibles:")
    for key in options:
        print(f"  {key} -> {input_descriptions[key]} (Ir a {options[key]})")
    
    user_input = input("\nSelecciona un número o escribe 'exit' para salir: ").strip()

    if user_input.lower() == 'exit':
        if current_state == accepting_state:
            print("\nEl coche terminó en el estado de aceptación (CERRADO).")
        else:
            print(f"\nEl coche quedó en {current_state}.")
        break

    next_state = returnNextState(current_state, user_input)
    
    if next_state == errorState:
        print(f"\nERROR: La entrada '{user_input}' no es válida para {current_state}.")
    else:
        current_state = next_state