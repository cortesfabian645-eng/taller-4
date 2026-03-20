def segundos_a_min_seg(segundos):
    minutos = segundos // 60
    seg_restantes = segundos % 60
    return minutos, seg_restantes

print(segundos_a_min_seg(125)) 