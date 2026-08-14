def salvar_carro(marca, modelo, cor, ano, placa):
    print(f"Carro inserido com sucesso! {marca}/{modelo}/{cor}/{ano}/{placa}")
carro = salvar_carro("Nissan", "Versa", "Azul celeste", 2020, "PBS4U65")
print(carro)
carro2 = salvar_carro(modelo="Versa", marca="Nissan", placa="PBS4U65", cor="Azul celeste", ano=2020)
carro2b = salvar_carro(**{"modelo": "Versa", "marca": "Nissan", "placa": "PBS4U65", "cor": "Azul celeste", "ano": 2020})
print(carro2 and carro2b)
def calcucar_total(numeros):
    return sum(numeros)
soma = calcucar_total ([10, 15])
print(soma)