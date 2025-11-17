import os
ruta_script = os.path.dirname(os.path.abspath(__file__))

ruta_historial = os.path.join(ruta_script, "historial.txt")

def fondo (superficies, manosF):

    resultadoF = []

    for superficie in superficies:
        sup = float(superficie)
        res = (sup * manosF)/4.53
        resultadoF.append(round(res,4))
    print (resultadoF)
    return (resultadoF)

def pintura (superficies, manosP):

    resultadoP = []

    for superficie in superficies:
        sup = float(superficie)
        res = (sup * manosP)/6.42
        resultadoP.append(round(res,4))
    print (resultadoP)
    return (resultadoP)

continuar = 'S'

while continuar.upper() == 'S':
    print ('Cons = (sup * manos)/RendP')

    superficies = []
    cantidad = int(input("cantidad de numeros a calcular:"))

    for i in range(cantidad):
        valor = float(input("Superficie:"))
        superficies.append(valor)
    
    calculo = str(input ("A calular fondo o pintura F/P: "))
    res = ()
    resp = ()

    while calculo.upper() == "F" or calculo.upper() == "P":
        if calculo.upper() == "F":
            manosF = int(input ("Manos: "))
            res = fondo(superficies, manosF)
        elif calculo.upper() == "P":
            manosP = int(input ("Manos: "))
            resp = pintura(superficies, manosP)

        calculo = str(input ("Desea calcular fondo o pintura nuevamente? F/P: "))

    continuar = input("Desea continuar? S/N: ")


if res != "":
    with open(ruta_historial, "a") as historial:
        historial.writelines(
            "Fondo:" + "\n" +
            "Superficie: " + str(superficies) + "\n" +
            "Consumos: " + str(res) + "\n"
            )
if resp != "":    
    with open(ruta_historial, "a") as historial:
        historial.writelines(
            "Pintura:" + "\n" +
            "Superficie: " + str(superficies) + "\n" +
            "Consumos: " + str(resp) + "\n"
            )
        
