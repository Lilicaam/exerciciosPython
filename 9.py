import random
cont=1
print("Advinhação de números")
aleatorio= random.randint(1,50)
n = int(input("Digite um número de 1 a 50. Você tem 5 tentativas: "))
if aleatorio<n:
    print("O seu número é maior.")
elif aleatorio>n:
    print("O seu número é menor")
if aleatorio==n:
    print("Você acertou! Parabéns!")
while cont<5:
    n=int(input("Tente novamente: "))
    cont+=1
    if aleatorio==n:
        print("Você acertou! Parabéns!")
        break
    elif aleatorio>n:
        print("O seu número é menor")
    if aleatorio<n:
        print("O seu número é maior")