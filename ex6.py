valor = float(input("Digite o valor do produto: "))

if valor > 100:
    valor_final = valor * 0.9   # 10% de desconto
    print("Preço com desconto:", valor_final)
else:
    print("Preço sem desconto:", valor)



