def crear_neurona(pesos=None, sesgo=0):
    if pesos is None: pesos = []
    if not isinstance(sesgo, int): sesgo = 0

    return {"pesos": pesos, "sesgo": sesgo}
    
    

def sumar_pesos(neurona, entradas):
    acumulador = 0

    for peso, entrada in zip(neurona["pesos"], entradas):
        acumulador += peso * entrada
    return acumulador + neurona["sesgo"]


if __name__ == "__main__":
    estupida = crear_neurona([1, 1, 1], 2)
    print(estupida)
    print(sumar_pesos(estupida, [2, 2, 2]))