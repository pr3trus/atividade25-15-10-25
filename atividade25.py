# Crie um programa que pergunte a quantidade de um produto em estoque. Se for igual a 0, exiba “Produto esgotado.” Se for até 5, exiba “Estoque baixo.” Caso contrário, exiba “Estoque normal.”
produtos = {
    "Sapatos": 0,
    "Camisetas": 5,
    "Shorts": 10
}

produto_desejado = input("Insira o produto desejado: ")

if produto_desejado == "Sapatos":
    print("Produto fora de estoque")
elif produto_desejado == "Camisetas":
    print("Estoque em média quantidade")
elif produto_desejado == "Shorts":
    print("Produto em estoque normal")
else:
    print("Produto fora de estoque")