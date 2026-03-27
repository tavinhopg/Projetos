#1 informações do usuário
nome_aparelho = input("Digite o nome do aparelho (ex: Geladeira):")
potencia = float(input(f"Digite a potência da(o) {nome_aparelho} em Watts (W):"))
horas_dia = float(input(f"Digite o tempo médio de uso diário em horas:"))

# 2 Calculo
consumo_mensal = (float(potencia) * float(horas_dia) * 30) / 1000

#3 resultado
print("Aparelho: " + nome_aparelho)
print("Consumo estimado: " + str(consumo_mensal) + " kWh/mês")