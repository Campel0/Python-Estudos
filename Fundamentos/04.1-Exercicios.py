#Crie um programa que leia um número Real qualquer
#pelo teclado e mostre na tela a sua porção inteira

import math

real = float(input("Digite um número real: "))

arredonda = math.trunc(real)

print(f"A parte inteira do número é {arredonda}")

print("\n===================\n")

