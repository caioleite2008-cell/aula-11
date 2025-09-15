# Solicita o nome da pessoa
nome = input("Digite o nome da pessoa: ")

# Solicita o peso em kg
peso = float(input("Digite o peso (kg): "))

# Solicita a altura em metros
altura = float(input("Digite a altura (m): "))

# Calcula o IMC
imc = peso / (altura ** 2)

# Classifica o IMC
if imc < 18.5:
    classificacao = "Abaixo do peso"
elif 18.5 <= imc <= 24.9:
    classificacao = "Peso normal"
elif 25 <= imc <= 29.9:
    classificacao = "Sobrepeso"
else:
    classificacao = "Obesidade"

# Mostra o resultado
print(f"\nNome: {nome}")
print(f"IMC: {imc:.2f}")
print(f"Classificação: {classificacao}")
