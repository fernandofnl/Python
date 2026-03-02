# Tabela de IMC:
# Abaixo de 19.1: Abaixo do Peso
# Entre 19.1 e 25.8: Peso normal
# Entro 25.9 e 27.3: Pouco acima do peso
# Entre 27.4 e 32.3: Acima do peso
# Acima de 32.4: Obesidade
# Fórmula do IMC: Peso / (altura * altura)

def calcular_imc(altura, peso):
    resultado = peso / (altura * altura)
    return resultado

altura = float(input("Digite o valor da altura em metros(m): "))
peso = float(input("Digite o valor do peso em quilos(Kg): "))

imc = calcular_imc(altura, peso)
print(f"O valor do IMC é: {imc:.2f}")

if imc < 19.1:
    print("Abaixo do peso")
elif imc >= 19.1 and imc <= 25.8:
    print("Peso normal")
elif imc >= 25.9 and imc <= 27.3:
    print("Um pouco acima do peso")
elif imc >= 27.4 and imc <= 32.3:
    print("Acima do peso")
elif imc >= 32.4:
    print("Obesidade")