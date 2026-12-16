#(a) lea gastos.csv con el módulo csv;
#(b) limpie los datos: quite espacios, pase las categorías a minúsculas, salte las filas sin monto y convierta el monto a número;
#(c) agrupe: total gastado por categoría;
#(d) guarde el resultado en resumen.json con el módulo json.
#Documentación permitida: csv y json. Para ejecutar:

import csv  # Es un modulo que sirve para leer  archivos  CSV

with open ("gastos.csv", encoding="utf-8") as archivo:    #esto sirve para abrir el archivo
    lector = csv.DictReader(archivo)                      #lee cada fila como un diccionario
    for fila in lector:                                   # recorre las filas una por una
        print(fila)                                       # muestra la fila en pantalla