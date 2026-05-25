def soma(a,b):
        return a + b
def divisao(a,b):
      return a / b

print ("CALCULADOR DE MÉDIA DE APROVAÇÃO")

while True:

    presenca = int (input("Frequência: "))
    nota1 = float(input("Prova 1: "))
    nota2 = float(input("Prova 2: "))

    resultado = soma(nota1, nota2)
    resultado2 = divisao (resultado, 2)

    if resultado2 >= 7 and presenca >= 75:
        print("APROVADO")

    elif 5<= resultado2 < 7 and presenca >= 75:
        print("RECUPERAÇÃO")

    elif resultado2 <5 or presenca < 75:
        print("REPROVADO")
    
    sair = input("Deseja sair? ")
        
    if not sair == "sim":
        continue 
        
    print("ENCERRANDO...")
    break