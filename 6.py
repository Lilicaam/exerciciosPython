tempMaior = None
tempMenor = None

while True:
    temp=float(input("Digite as temperaturas (0 para sair): "))
    if temp ==0:
        print("Programa encerrado")
        break
    if tempMaior is None or temp > tempMaior:
        tempMaior = temp
    if tempMenor is None or temp < tempMenor:
        tempMenor = temp

if tempMaior is not None and tempMenor is not None:
    print("A maior temperatura foi: ", tempMaior)
    print("A menor temperatura foi: ", tempMenor)
else:
    print("Nenhuma temperatura registrada.")