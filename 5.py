num=int(input("Digite uma base: "))
potencia=int(input("Digite um expoente: "))
resultado=1
for _ in range (potencia):
    resultado*=num
print(resultado)