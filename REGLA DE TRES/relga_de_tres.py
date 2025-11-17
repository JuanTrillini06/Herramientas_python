import os
ruta_script = os.path.dirname(os.path.abspath(__file__))

ruta_historial = os.path.join(ruta_script, "historial.txt")

def regla (valorUno, valorDos, valoresTres):

    resultados = []

    for valor in valoresTres:
        valorTres = float(valor)
        resultado = (valorUno * valorTres)/valorDos
        resultados.append(round(resultado,2))
    
    print(resultados)
    return(resultados)

continuar = 'S'

while continuar.upper() == 'S':
    print ('(valor uno x valor tres)/valor dos ')
    valorUno = float(input ("valor uno:"))
    valorDos = float(input ("valor dos:"))
    valoresTres = []

    cantidad = int(input("cantidad de numeros a calcular:"))

    for i in range(cantidad):
        valor = float(input("numero:"))
        valoresTres.append(valor)

    res = regla(valorUno, valorDos, valoresTres)
    continuar = input("Desea continuar? S/N: ")
    with open(ruta_historial, "a") as historial:
        historial.writelines(
            str(valorUno) + "-(resultado)->" + str(res) + "\n" +
            str(valorDos) + "------------->" + str(valoresTres) + "\n" +
            "-----" + "\n"
            )
