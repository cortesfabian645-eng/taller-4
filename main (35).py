def calcular_docenas_unidades(cantidad):
    docenas = cantidad // 12
    unidades = cantidad % 12
    return docenas, unidades

print(calcular_docenas_unidades(25))  