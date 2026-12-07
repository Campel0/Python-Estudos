#Crie um algoritmo que leia um número e mostre
#o seu dobro, triplo e raiz quadrada

import math

numero = int(input("Digite um número: "))
dobro = numero * 2
triplo = numero * 3
raiz = math.sqrt(numero)

print(f"Dobro do número {numero}: {dobro}")
print(f"Triplo de {numero}: {triplo}")
print(f"Raiz quadrada de {numero}: {raiz}")

print("\n============\n")

#Desenvolva um programa que leia as duas notas
#de um aluno, calcule e mostre sua média

notaUm = float(input("Digite sua primeira nota: "))
notaDois = float(input("Digite sua segunda nota: "))

soma = notaUm + notaDois
media = soma / 2

print(f"Media das notas: {media}")

print("\n============\n")

#Escreva um programa que leia um valor em metros
#e exiba convertido em centímetros e milímetros

metros = float(input("Digite o valor em metros: "))

centimetro = metros * 100
milimetro = centimetro * 10

print(f"Valor em centímentros: {centimetro}")
print(f"Valor em milímetros: {milimetro}")

print("\n============\n")

#Faça um programa que leia um número inteiro
#qualquer e mostre na tela a sua tabuada

numeroTabuada = int(input("Digite um número para saber a sua tabuada: "))

print(f"{numeroTabuada} X 0 : {numeroTabuada * 0}")
print(f"{numeroTabuada} X 1 : {numeroTabuada * 1}")
print(f"{numeroTabuada} X 2 : {numeroTabuada * 2}")
print(f"{numeroTabuada} X 3 : {numeroTabuada * 3}")
print(f"{numeroTabuada} X 4 : {numeroTabuada * 4}")
print(f"{numeroTabuada} X 5 : {numeroTabuada * 5}")
print(f"{numeroTabuada} X 6 : {numeroTabuada * 6}")
print(f"{numeroTabuada} X 7 : {numeroTabuada * 7}")
print(f"{numeroTabuada} X 8 : {numeroTabuada * 8}")
print(f"{numeroTabuada} X 9 : {numeroTabuada * 9}")
print(f"{numeroTabuada} X 10 : {numeroTabuada * 10}")

print("\n============\n")

#Crie um programa que leia quanto dinheiro tem na carteira 
#e mostre quantos Dolares ela pode ter

carteira = float(input("Digite o seu saldo: "))

dolar = 5.71
conversao = carteira / dolar

print(f"Valor da saldo em Dolar: {conversao:.2f}")


print("\n============\n")

#Faça um programa que leia a largura e a altura de uma parede
#em metros, calcula sua área e a quantidade de tinta 
#necessária para pintá-la, sabendo que cada litro de tinta,
#pinta uma área de 2m2

largura = float(input("Qual a largura: "))
altura = float(input("Qual a altura: "))

area = largura * altura
litro = area / 2

print(f"Será necessário {litro:.2f} litros para uma area de {area:.2f}")

print("\n============\n")

#Faça um algoritmo que leia o preço de um produto
#e mostre seu novo preço, com 15% de desconto

preco = float(input("Digite o preço: "))

desconto = preco * 0.15
valorFinal = preco - desconto

print(f"Valor do produto com 15% de desconto: {valorFinal:.2f}")

print("\n============\n")

