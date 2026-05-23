import random
print("PARTIDOS")
lista_equipos =["Barcelona", "Real Madrid", "Atletico Madrid", "Bayer Munich", "PSG", "Manchester City", "Liverpool", "Juventus",0,0]
num_e=len(lista_equipos)-2
print (num_e)

def generar_encuentros(lista_equipos):
    for i in range(0,num_e):
        num_random=random.randint(0,num_e-1)
        if i!=num_random:
            if i>num_random:
                A=lista_equipos.pop(i)
                B=lista_equipos.pop(num_random)
            else:
                B=lista_equipos.pop(num_random)
                A=lista_equipos.pop(i)
            lista_equipos.insert(i,B)
            lista_equipos.insert(num_random,A)
    lista_equipos.pop(-1)
    lista_equipos.pop(-1)
    return lista_equipos
lista_equipos=generar_encuentros(lista_equipos)

print(lista_equipos)
for i in range (0,num_e,2):
    
    print (lista_equipos[i],'vs',lista_equipos[i+1])
