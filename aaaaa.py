#lista principais funcoes
"""
lista = [1,2,3,4,5]

print(lista)
print(lista[0])
print(lista[1])
print(lista[2])
print(lista[3])
print(lista[4])

#apaga o indice todo e se nao passar nada apaga a ultima posição
lista.pop(2)
print(lista)

lista.append(66)
print(lista)
"""
"""
#usando for
nomes=['paulo', 'ana','pedro','maria']
for item in nomes:
    print(item)
"""
"""
numero = []
for i in range(5):
    n = int(input("informe um numero:"))
    if n == 0:
        break
    numero.append(n)
    print(numero)
"""
"""
lista = [3, 5, 7, 8, 5, 9, 8, 10]
lista.insert(4, 200)
print(lista)
"""
"""
import random

lista = []
for i in range(20):
    n=random.randint(1,50)
    lista.append(n)
    print(lista)
"""
"""
lista = [3, 5, 7, 8, 5, 9, 8, 10]
print(lista.index(4))
"""
"""
lista = [3, 5, 7, 10, 10, 9, 8, 10]
if 10 in lista:
 print('Item encontrado')
else:
 print('Item não encontrado')
"""
"""
lista = [3, 5, 7, 8, 5, 9, 5, 5]
lista.remove(5)
print(lista)
"""
"""
lista = [3, 5, 7, 8, 5, 9, 5, 5]
while 5 in lista:
    lista.remove(5)
print(lista)
"""
"""
#ordem crescente
lista = [1, 4, 6, 20, 1, 64, 5, 2, 10]
lista.sort()
print(lista)
"""
"""
#ordem decrescente
lista = [1, 4, 6, 20, 1, 64, 5, 2, 10]
lista.sort(reverse=True)
print(lista)
"""
"""
#retorna o menor elemento
lista = [3, 10, 7, 8, 1, 9, 8, 5, 8]
print(min(lista))
"""
"""
#retorna o maior elemento
lista = [3, 10, 7, 8, 1, 9, 8, 5, 8]
print(max(lista))
"""
"""
#soma tudo
lista = [3, 10, 7, 8, 1, 9, 8, 5, 8]
print(sum(lista))
"""
"""
#junçao de listas
lista1 = [4, 7, 8, 3]
lista2 = [3, 4]
lista3 = lista1 + lista2
print(lista3)
"""
"""
#matriz (lista de caracter)
nomes=['allen','andre','maria','ana']
for item in nomes[0]:
    print(item)
"""
