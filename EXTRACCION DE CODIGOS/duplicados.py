import re
import os

ruta_script = os.path.dirname(os.path.abspath(__file__))

archivo_lista = ruta_script + "/" + input("nombre del listado: ") +  ".txt"
archivo_unidad = ruta_script + "/" + input("codigo de la unidad: ") +  ".txt"
archivo_salida = ruta_script + "/output.txt"


def extraer_codigos(archivo_entrada):
    # Expresión regular para el formato 00.x.xx.00000
    patron = r'\b\d{2}\.[a-z]\.[a-z]{2}\.\d{5}\b'

    codigos = set()  # Usamos un conjunto (set) para evitar duplicados automáticamente

    # Leer el archivo línea por línea
    with open(archivo_entrada, 'r', encoding='utf-8') as f:
        for linea in f:
            # Buscar todos los códigos que cumplDe igual an el patrón en esa línea
            encontrados = re.findall(patron, linea.lower())
            codigos.update(encontrados)  # update() agrega sin duplicar

    # Ordenamos los códigos para un resultado más limpio (opcional)
    codigos_ordenados = sorted(codigos)
    
    print(f"✅ Se extrajeron {len(codigos_ordenados)} códigos únicos")
    return(codigos_ordenados)
    
def grabar_codigos(array_codigos, archivo_salida):
    # Escribir los códigos en el archivo de salida (uno por línea)
    with open(archivo_salida, 'w', encoding='utf-8') as f:
        for codigo in array_codigos:
            codigo_mayusc = codigo.upper()
            f.write(codigo_mayusc + '\n')
        
    print(f"📝 archivo guardado correctamente con {len(array_codigos)} entradas")


listado = extraer_codigos(archivo_lista)
unidad = extraer_codigos(archivo_unidad)
nuevo_listado = [x for x in unidad if x not in listado]

grabar_codigos(nuevo_listado, archivo_salida)

salir = input("Presione enter para salir ▶️")
            