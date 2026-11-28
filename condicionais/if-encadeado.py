# Dirigir o próprio veículo
# Ir de Uber
# Carona
# Opção Inválida

print("Menu: ")
print("\t 1) Carro Próprio")
print("\t 2) Uber")
print("\t 3) Carona")
print("\t 4) Moto")
print("\t 5) Bicicleta")

opcao = int(input("Escolha uma opção: "))
# informe a opção escolhida pelo usuário

if opcao == 1 :
    print()
    print("Você decidiu ir de Carro Próprio 🚗")

elif opcao == 2 :
    print()
    print("Você decidiu ir de Uber 🚗")

elif opcao == 3 :
     print()
     print("Você decidiu ir de Carona 🚌")

elif opcao == 4 :
    print()
    print("Você decidiu ir de Moto 🏍️")

elif opcao == 5 :
    print();
    print("Você decidiu ir de Bicicleta 🚴")
else :
    print()
    print("Opção Inválida ❌")   
   