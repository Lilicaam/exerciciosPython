#questão 01
import random
lista=["Alice", "Adna", "Maria", "Alisson", "Marrie", "Ancelmo", "Ediene", "Vitória B.", "Fernanda", "Ravy", "Danilo", "Mariane", "Sofia", "Anny", "Luan"]
print(lista)
nomes=[]
for l in range (15):
    sorteio=random.choice(lista)
    lista.remove(sorteio)
    nomes.append(sorteio)
print(nomes)
print(lista)