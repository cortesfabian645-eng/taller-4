def interes_compuesto(capital, tasa, años):
    return capital * (1 + tasa) ** años

print(interes_compuesto(1500000, 0.02, 10))  