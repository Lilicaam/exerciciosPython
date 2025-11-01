palavra=str(input("Digite uma palavra que eu verificarei se ela é palíndroma: "))
palavrasemespaço=palavra.replace(" ","")
palavraminuscula=palavra.lower()
palavrainvertida=palavraminuscula[::-1]
if palavrainvertida == palavraminuscula:
    print("É palíndromo.")
else:
    print("Não é palíndromo.")