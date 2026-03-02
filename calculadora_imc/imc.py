def calcular_imc(altura, peso):
    resultado = peso / (altura * altura)
    return resultado

altura = float(input("Digite o valor da altura em metros(m): "))
peso = float(input("Digite o valor do peso em quilos(Kg): "))

imc = calcular_imc(altura, peso)
print(f"O valor do IMC é: {imc:.2f}")