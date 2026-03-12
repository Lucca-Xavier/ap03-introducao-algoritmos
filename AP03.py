"""

min = input("Insira a quantidade de minutos: ")
min_dec = float(min)
hrs = (min_dec/60)
print(f"minutos: {min_dec:.0f}")
print(f"horas: {round(hrs, -1):.0f}")



---------------------------------------------------------------------------------------------------------
EXERCICIO 6

paginas = float(input("Insira o numero total de paginas do livro: "))
avgPalavras = float(input("Insira o numero medio de palavras por pagina: "))
avgVelocidade = float(input("Insira a media de palavras que voce consegue ler por minuto: "))
minutosPorDia = float(input("Insira a quantidade de minutos dedicados por dia a leitura: "))

totalPalavras = (paginas * avgPalavras)
totalTempo = (totalPalavras / avgVelocidade)
totalDias = (totalTempo / minutosPorDia)


print("Planejamento de leitura \n------------------------------")

print(f"Total de palavras no livro: {totalPalavras: .0f}")
print(f"Tempo total de leitura (minutos): {totalTempo: .0f}")
print(f"Tempo total de leitura (horas): {(totalTempo/60): .0f}")
print(f"Dias estimados para terminar o livro: {totalDias: .0f}")

---------------------------------------------------------------------------------------------------------
EXERCICIO 5

avgDistancia = float(input("Qual a distancia media percorrida em cada entrega (em kms)? ").replace(",", "."))
avgEntregasDia = float(input("Qual a media de entregas realizadas por dia? ").replace(",", "."))
diasSemana = float(input("Quantos dias o veiculo trabalha por semana? ").replace(",", "."))
avgConsumo = float(input("Qual o consumo medio do veiculo em km/l? ").replace(",", "."))
precoCombustivel = float(input("Qual o preco do combustivel em R$/l? ").replace(",", "."))

totalDistanciaDia = avgDistancia * avgEntregasDia
totalDistanciaSemana = totalDistanciaDia * diasSemana
totalCombustivelSemana = totalDistanciaSemana / avgConsumo
totalPrecoCombustivelSemana = totalCombustivelSemana * precoCombustivel



print("Relatório de operação do veículo\n--------------------------------")
print(f"Distância diária (km): {totalDistanciaDia: .2f}")
print(f"Distância semanal (km): {totalDistanciaSemana: .2f}")
print(f"Combustível necessário (litros): {totalCombustivelSemana: .2f}")
print(f"Custo semanal de combustível (R$): {totalPrecoCombustivelSemana: .2f}")
"""
