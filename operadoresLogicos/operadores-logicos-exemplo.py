# operadores lógicos
# and - ambas as expressões devem retornar verdadeiras
# or - basta apenas uma das expressões retornar verdadeiras
# not - inverte o resultado da expressão lógica

idade = int(input("Digite sua idade: "))
ingresso = input("Você tem ingresso? s/n ")

# conjugar com operador and
if not (idade >= 18 or ingresso == "s") :
    print("Seja bem vindo a festa 🥳")
else :
    print("Você não pode entrar na festa 😢")