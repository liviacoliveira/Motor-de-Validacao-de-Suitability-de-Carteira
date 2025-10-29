# cria as variáveis de entrada de exemplo
perfil_cliente = {"perfil": "Moderado", "score_max_risco": 2.5}

carteira_atual = [
    {"ativo": "CDB XPTO", "risco": 1.2, "valor_investido": 50000},
    {"ativo": "Ação ABC", "risco": 4.0, "valor_investido": 10000}
]

nova_ordem = {"ativo": "FII YYY", "risco": 3.5, "valor_ordem": 5000}

# cria as variáveis de soma necessárias para o cálculo do risco e as define inicialmente como zero 
soma_ponderada = 0
soma_valores = 0 

# cálculo do risco atual da carteira
for ativo in carteira_atual:
    soma_ponderada += ativo["risco"] * ativo["valor_investido"]
    soma_valores += ativo["valor_investido"]

risco_atual = soma_ponderada / soma_valores

# cálculo do risco projetado (após nova compra) 
soma_ponderada += nova_ordem["risco"] * nova_ordem["valor_ordem"]
soma_valores += nova_ordem["valor_ordem"]

risco_projetado = soma_ponderada / soma_valores

# verificação do desenquadramento 
limite_alerta = perfil_cliente["score_max_risco"] * 1.1

# define decisão com base no risco projetado
if risco_projetado <= perfil_cliente["score_max_risco"]:
    resultado = {
        "status": "Aprovado",
        "risco_projetado": round(risco_projetado, 2),
        "mensagem": "Ordem executada. Carteira em conformidade."
    }

elif risco_projetado <= limite_alerta:
    resultado = {
        "status": "Alerta",
        "risco_projetado": round(risco_projetado, 2),
        "mensagem": f"Atenção: O risco da carteira ultrapassará o limite de {round(limite_alerta, 2)}. É necessário termo de ciência."
    }

else:
    resultado = {
        "status": "Rejeitado",
        "risco_projetado": round(risco_projetado, 2),
        "mensagem": "Risco excessivo. A operação viola a política de Suitability."
    }

# exibe o resultado final
print(resultado)
