nome = input("Digite seu nome: ")
cargo = input("Digite seu cargo: ")
salario = float(input("Digite seu salário: "))

if salario <= 1000 :
    salarioAcresc = salario + (salario * 0.1)
    print(f"Seu salário somado com o acréscimo é igual a: {salarioAcresc:.2f} R$")

else :
    print(f"Seu salário é igual a: {salario:.2f} R$")