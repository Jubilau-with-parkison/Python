# n1 = "Pedro"
# num = 11
# print("Fala mundo!")
# nome = input("Qual é seu nome?")
# print("Olá " + nome)

idade = int(input("Qual sua idade?"))
if idade >= 60:
    print("É um idoso, ", idade)
elif idade >= 18:
    print("É um adulto, ", idade)
elif idade >= 12:
    print("É um adolescente, ", idade)
else:
    print("É uma criança", idade)

def comprimentar(nome):
    print("Olá ", nome)
comprimentar("Pedro")