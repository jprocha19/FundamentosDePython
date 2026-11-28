import os
os.system("cls" if os.name == "nt" else "clear")

def saudacao() :
    print("Olá boa tarde =)")


    saudacao()
    saudacao()
    saudacao()
    

print("Bem Vindo a Calculadora")
opcao = -1
while opcao != 0 :
    
    print("Menu")
    print()
    print("\t1) Soma")
    print()
    print("\t2) Subtração")
    print()
    print("\t3) Multiplicação")
    print()
    print("\t4) Divisão")
    print()
    print("\t0) Sair")
    opcao = int(input("Opção: "))
    

    if opcao == 1:
       num = float(input("Digite um número: "))
       num2 = float(input("Digite outro número: "))
       r = num + num2
       print(f"O resultado da operação é igual a: {r:.2f}")
       
    elif opcao == 2:
        num = float(input("Digite um número: "))
        num2 = float(input("Digite outro número: "))    
        r = num - num2
        print(f"O resultado da operação é igual a: {r:.2f}")

    elif opcao == 3:
        num = float(input("Digite um número: "))
        num2 = float(input("Digite outro número: "))
        r = num * num2
        print(f"O resultado da operação é igual a: {r:.2f}")

    elif opcao == 4:
        num = float(input("Digite um número: "))
        num2 = float(input("Digite outro número: "))   
        if  num2 == 0:
                    print("Para a divisão digite um número diferente de 0!⚠️")
                    num2 = float(input("Digite um novo número: "))
        r = num / num2 
        print(f"O resultado da operação é igual a: {r:.2f}")
                
    elif opcao == 0:
        print("Encerrando o programa.")

    else:
        print("Digite uma opção válida!")

