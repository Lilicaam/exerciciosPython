itens = []

print("Você tem uma lista chamada 'itens'")
print("1-Adicionar item")
print("2-Remover item")
print("3-Mostrar lista")
print("4-Sair")

while True:
    opc = input("Qual item você deseja? ")

    if opc == "1":
        var = input("O que quer adicionar: ")
        itens.append(var)
        print("item adicionado!")

    elif opc == "2":
        var2 = input("O que quer remover: ")
        if var2 in itens:
          itens.remove(var2)
          print("item removido!")
        else:
          print("item não encontrado!")

    elif opc == "3":
        print(itens)

    elif opc == "4":
        print("Encerrado com sucesso")
        break

    else:
        print("Item inválido")