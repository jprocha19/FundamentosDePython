nome = input("Digite seu nome: ")
sal = float(input("Digite seu salário: "))

if sal < 500 :
    salAjuste = sal + (sal * 0.3)
    print(f"Sr(a) {nome} Seu salário ajustado é igual a : {salAjuste:.2f}R$")

else:
    print(f"Sr(a) {nome} Você não tem acesso ao bônus, logo seu salário permanece: {sal:.2f}R$")