precoCompra = float(input("Digite o preço da compra: "))
percent = float(input("Digite o percentual a ser aplicado: "))
#acrescimo = (percent * precoCompra) / 100
valor = precoCompra + (precoCompra * percent / 100)

if percent < 50 :
    print("O produto será vendido com uma margem muito pequena de lucro.")
    print(f"O valor do produto é igual a: {valor:.2f}R$")
else:
    print(f"O valor do produto é igual a: {valor:.2f}R$")
    print("")
    print("Fortaleceu, arigatô amigo")