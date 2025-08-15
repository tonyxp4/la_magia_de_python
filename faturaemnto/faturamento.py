with open ("faturamento.txt", "r") as texto :
    produtos = texto.read()
    list_de_produto = produtos.split("\n")
    list_de_produto = list_de_produto[1:]
    list_de_produto = [linhas for linhas in list_de_produto if linhas.strip()]

total = 0
for valores in list_de_produto :
    pt = valores.find(";")
    valor = float(valores[pt+1 : ].strip())
    total += valor
print(total)