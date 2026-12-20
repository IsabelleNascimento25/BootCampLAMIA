from functools import reduce


def aplicar_reajuste_percentual(porcentagem):
    fator = 1 + (porcentagem / 100) 
    # Converte percentual em multiplicador

    def calcular_novo_preco(preco_original):
        return preco_original * fator  
    # Lembra do fator e aplica no preço

    return calcular_novo_preco


precos_atuais = [45.00, 120.00, 89.90, 250.00, 15.50]

funcao_reajuste_10 = aplicar_reajuste_percentual(10.0)
precos_reajustados = list(map(funcao_reajuste_10, precos_atuais))  
# Aplica o reajuste em cada item


def acumular_valores(acumulador, preco):
    return acumulador + preco 
 # Soma o item atual ao total acumulado


faturamento_projetado = reduce(acumular_valores, precos_reajustados, 0.0)  
# Reduz a lista a um total
total_original = reduce(acumular_valores, precos_atuais, 0.0)
diferenca_bruta = faturamento_projetado - total_original

print(f"Preços originais: {precos_atuais}")
print(f"Preços com 10% de aumento: {precos_reajustados}")
print(f"Soma total original: R$ {total_original:.2f}")
print(f"Soma total com aumento: R$ {faturamento_projetado:.2f}")
print(f"Diferença gerada: +R$ {diferenca_bruta:.2f}")