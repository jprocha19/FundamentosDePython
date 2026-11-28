# Definição das Funções
def saudacao() :
    print("Olá")


saudacao()

# Crie uma função com nome que você quiser que printe qualquer coisa
# Logo em seguida você deverá chamar essa função
def senai() :
    print("Curso de Python")

senai()

def imprimeNome(nome) :
    print(f"Nome informado:{nome}")

def nomeCompleto(nome, sobrenome) :
    print(f"Nome : {nome}")
    print(f"Sobrenome : {sobrenome}")
    print(f"Nome Completo: {nome} {sobrenome}")

def dobro(num) :
    resultado = num * 2
    return resultado
    return f"Dobro do Número Informado : {num} é {num * 2}"

def devolveLivro(livro) :
    return f"Devolução:  {livro}"


    # Código do Programa
saudacao()
senai()
imprimeNome("João")
nomeCompleto("João", "Rocha")
dobro(10)
devolveLivro("Os Crimiosos Vieram Para O Chá")
devolucao = devolveLivro("Os Crimiosos Vieram Para O Chá")
print(devolucao)

double = dobro(100)
print(f"O dobro é {double}")


def triplo(tres) :
    return tres*3


triple = triplo(100)
print(f"O triplo é igual a: {triple}")




