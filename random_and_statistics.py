import numpy as np

#O rng np.random.default_rng() serve para criar um gerador de números aleatórios.
rng = np.random.default_rng()

#caso eu queira apenas um número aleatório eu crio uma variável, chamo o nosso gerador e o método random, ex:
numero_aleatorio = rng.random()
print(numero_aleatorio)
#posso criar um array aleatório também, só colocar a quantidade de elementos no método random
array_aleatorio = rng.random(5)
print(array_aleatorio)
#por default, esse número aleatório é sempre entre 0 e 1, caso eu queira algum número diferente eu vou precisar mutiplicar por algum múltiplo de 10, exemplo, quero criar um array de 7 números aleatórios entre 1 a 100.
array_aleatorio2 = rng.random(7) * 100
print(array_aleatorio2)
#Geralmente trabalhamos com números aleatórios na empresa quando está tendo dificuldade de acessar o banco original, pois, depois só reaplicar o código para os valores reais.

#Criando um array de números inteiros.
array_inteiro = rng.integers(low=50, high=200, size=30)
print(array_inteiro)
#Para criar um array que o valor não fique alterando sempre quando rodarmos o código é necessário criar um novo método gerador e atribuir algum parâmetro, um número inteiro.
print("-------------------------------")

rng = np.random.default_rng(42)
array_fixo_inteiro = rng.integers(low=50, high=200, size=30)
print(array_fixo_inteiro)

#a partir desse array fixo podemos trabalhar com alguns comandos.
#se levarmos em considedração que cada elemento do nosso array fixo representa um dia da semana, podemos analisar da seguinte forma:
menor_venda = min(array_fixo_inteiro)
maior_venda = max(array_fixo_inteiro)
print(f"A maior venda foi de {maior_venda} e a menor venda foi de {menor_venda}")
#para localizar o dia de maior e menor venda
dia_menor_venda = np.argmin(array_fixo_inteiro) +1
dia_maior_venda = np.argmax(array_fixo_inteiro) +1

print(f"{dia_maior_venda} foi o dia que mais vendeu e {dia_menor_venda} foi o dia que menos vendeu!")

media = np.mean(array_fixo_inteiro)
print(media)
mediana = np.median(array_fixo_inteiro)
print(mediana)
variancia = np.var(array_fixo_inteiro)
print(variancia)
desvio_padrao = np.std(array_fixo_inteiro)
print(desvio_padrao)
percentil = np.percentile(array_aleatorio, 25)
print(percentil)