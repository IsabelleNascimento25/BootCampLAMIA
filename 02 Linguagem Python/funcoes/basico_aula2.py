def saudacao(nome='Pessoa', idade=20):  # Valores padrão caso não sejam informados
    print(f"Bom dia {nome}!\n você nem parece ter {idade} anos.")

 # Multiplicação tem prioridade sobre a soma
def soma_e_multi(a, b, x): 
    return a + b * x


if __name__ == '__main__':  
    # Executa só quando o arquivo é rodado diretamente
    saudacao('Ana', idade=30)  
    # Sobrescreve os dois valores padrão