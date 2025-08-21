#o where no numpy funciona como umm filtro
import numpy as np

rng = np.random.default_rng()
salario_array_aleatorio = rng.integers(low=2000, high=7000, size=8)
print(salario_array_aleatorio)
#tirando a média do array salário para saber quem ganha acima da média e quem ganha abaixo
media_array = np.mean(salario_array_aleatorio)
print(media_array)
#utilizando o where como filtro
salarios_maiores_4k = np.where(salario_array_aleatorio > media_array)
print(salarios_maiores_4k)
#para filtros simples como o do exemplo acima, não é necessário utilizar o where, vc pode aplicar no próprio array. ex:
salario_maior_media = salario_array_aleatorio[salario_array_aleatorio > media_array]
print(salario_maior_media)
#no exemplo acima eu trouxe os salários que estiveram acima da média e o where me retornou a posição desses salários
#com o where eu posso também atribuir valores, por exemplo, eu quero da um bonus de 10% para todos os funcionários que estão abaixo da média.
novo_salario = np.where(salario_array_aleatorio < media_array,salario_array_aleatorio * 1.1, salario_array_aleatorio)
print(novo_salario)
#podemos atribuir também variáveis textuais, por exemplo "acima da média" ou "abaixo da média"
#também podemos utilizar as operações lógicas "e" e "ou", os simbolos são respectivamente "&" e "|", como mostra no exemplo abaixo
faixa_salarial = np.where((novo_salario > 3000)&(novo_salario < 5000))
print(faixa_salarial)
#podemos atribuir valores caso verdeiro ou caso falso nos exemplos acima utilizando & ou |
salarios_criterios = np.where((novo_salario < 3000) | (novo_salario > 5000),novo_salario*0.9,novo_salario)
print(salarios_criterios)