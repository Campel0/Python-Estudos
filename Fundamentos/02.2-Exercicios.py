# Crie um programa que leia dois números e mostre a soma entre eles.
print("Soma de Dois números")
numero1 = int(input("Digite um número: "))
numero2 = int(input("Digite um número: "))
soma = numero1 + numero2
print(f"Resultado: {soma}")

#Faça um programa que leia algo pelo terminal e mostre na tela
#seu tipo e todas as possiveis informações sobre ele.

print("Informações sobre algo")
algo = input("Digite algo: ")
print(f"Tipo ptimitivo: {type(algo)}")
print(f"É numerico? {algo.isnumeric()}")
print(f"É alfabético? {algo.isalpha()}")
print(f"É ASCII? {algo.isascii()}")