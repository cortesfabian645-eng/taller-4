Num_par = [2,4,6,8,10,12,14,16,18]

Num_par.append(20)                   
Num_par.append(int(input("Ingrese un número par: ")))  
Num_par.remove(int(input("Ingrese un número par a eliminar: ")))  
del Num_par[6]                       

print(Num_par)