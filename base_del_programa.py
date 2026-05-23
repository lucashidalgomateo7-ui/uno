import random
lista_encuentros =[]
print("PARTIDOS")
lista_equipos =["Barcelona", "Real Madrid", "Atletico Madrid", "Bayer Munich", "PSG", "Manchester City", "Liverpool", "Juventus"]
num_e=len(lista_equipos)
for i in range(0,num_e):
    lista_encuentros.append(0)

def generar_encuentros(lista_encuentros):
    for i in range(0,num_e):
        while True:
            num_random=random.randint(0,num_e-1)
            if lista_equipos[num_random] not in lista_encuentros and lista_encuentros[num_random]==0:
                lista_encuentros.pop(num_random)
                lista_encuentros.insert(i,lista_equipos[num_random])
                break
    return lista_encuentros
lista_encuentros=generar_encuentros(lista_encuentros)
for i in range (0,num_e,2):
    print (lista_encuentros[i],'vs',lista_encuentros[i+1])
print(lista_encuentros)
