def segundos_a_hms(segundos):
    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    seg_restantes = segundos % 60
    return horas, minutos, seg_restantes

print(segundos_a_hms(3665))  