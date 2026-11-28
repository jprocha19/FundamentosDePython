#criar um menu de opções
    #escolha uma opção:
    #   1) Soma
    #   2) Tabuada

# Desenha o menu
import os
os.system("cls" if os.name == "nt" else "clear")

print("Escolha uma opção: ")
print("\t 1) Soma Total")
print("\t 2) Tabuada")
opcao = int(input("Opção: ")) 
#captura a opção que o usuário digitar

if opcao == 1 :
    print("Você escolheu a opção 1")
    total = 0

    for x in range(1,3) :
        n = int(input("Digite um número: "))
        total = total + n

    print(f"Soma Total: {total}")

else : 
    print("Você escolheu a opção 2")
    tot = 0

    for y in range(1,3) :
        tabuada = int(input("Digite um número: "))
 
        print(f"A tabuada do {tabuada} é: ")

        for x in range(tabuada, (tabuada*10+1), tabuada):
            print(x)