def paga(horas, valor_hora):
    bruto = horas * valor_hora
    neto = bruto * 0.96  # retención 4%
    return neto

print(paga(40, 10000))  