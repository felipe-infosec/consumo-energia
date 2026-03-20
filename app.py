#Calculadora de Consumo Elétrico 

#Entrada
aparelho = input("Por favor, digite o nome do aparelho:")    
potencia = float(input("Qual é a potência do aparelho em watts (W)?(apenas números):"))
horas_diarias = float(input("Em média, por quantas horas esse aparelho é usado diariamente?(apenas números):"))
    
#Cálculo de Uso Mensal de Energia Elétrica 
consumo_mensal = (potencia*horas_diarias*30)/1000 

#Cálculo de Custo Mensal Aproximado
#O Preço do kWh é uma Estimativa Fixa
preco_kWh = 0.75
custo_estimado = consumo_mensal*preco_kWh

#Saída
print("\nResultado:")
print(f"O aparelho:{aparelho}, consome {consumo_mensal:.2f} kWh/mês, aproximadamente.")
print(f"Logo, o custo mensal de energia elétrica gerado por esse aparelho é cerca de R${custo_estimado:.2f}.")