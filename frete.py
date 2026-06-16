# Definindo a função principal do programa. Organizar o código em funções é uma boa prática.
def main():
    
    # --- ENTRADA DE DADOS ---
    
    # input() exibe a mensagem na tela e lê o que o usuário digita no teclado como texto.
    # float() pega esse texto digitado e converte em um número decimal (aceitando ponto).
    valor_litro_combustivel = float(input("Digite o valor do litro de combustível (R$): "))
    
    # Lê a distância digitada e converte o resultado para número decimal
    distancia = float(input("Digite a distância do frete em quilômetros: "))
    
    # int() pega o texto digitado e converte em um número inteiro (sem vírgula)
    quantidade_pecas = int(input("Digite a quantidade de peças que serão transportadas: "))
    
    # print() exibe a mensagem no terminal. O \n pula uma linha dentro do texto.
    print("Regiões para frete\n1 - Sul\n2 - Sudeste\n3 - Centro-oeste")
    
    # Lê a escolha da região e guarda a resposta como número inteiro
    regiao = int(input("Digite a região: "))
    
    # Lê o rastreamento como texto (string).
    # .strip() remove espaços em branco digitados sem querer no início ou no fim.
    # .upper() transforma a letra digitada em maiúscula, para facilitar a verificação da letra 'S'.
    rastreamento = input("Deseja rastreamento (S-Sim e N-Não)? ").strip().upper()


    # --- PROCESSAMENTO ---
    
    # Operador Ternário: Se o rastreamento for igual a 'S', a taxa recebe 200.00.
    # Else (senão), a taxa recebe 0.00. Tudo resolvido em uma única linha.
    taxa_rastreamento = 200.00 if rastreamento == 'S' else 0.00
    
    # Multiplica a distância pelo valor do litro para achar o custo do combustível
    valor_frete_km = distancia * valor_litro_combustivel
    
    # Cria as variáveis de valor_base e desconto, iniciando ambas com o valor zero
    valor_base = 0.0
    desconto = 0.0
    
    # Verifica qual região numérica foi escolhida
    if regiao == 1:
        # Atribui 1.00 ao valor base e 0.10 (10%) ao desconto na mesma linha
        valor_base, desconto = 1.00, 0.10
    elif regiao == 2: # elif significa "senão, se..." (usado para condições encadeadas)
        # Atribui 1.20 ao valor base e 0.12 (12%) ao desconto
        valor_base, desconto = 1.20, 0.12
    elif regiao == 3:
        # Atribui 1.30 ao valor base e 0.13 (13%) ao desconto
        valor_base, desconto = 1.30, 0.13
    else:
        # Se o usuário não digitou 1, 2 ou 3, exibe uma mensagem de erro
        print("Erro: Opção de região inválida!")

    # Inicializa o custo do frete das peças com zero
    valor_frete_pecas = 0.0
    
    # Verifica se uma região válida foi escolhida (garantindo que o valor_base seja maior que zero)
    if valor_base > 0:
        
        # Se a quantidade de peças for 1000 ou menos (não tem desconto)
        if quantidade_pecas <= 1000:
            # Multiplica a quantidade pelo preço base integral da região
            valor_frete_pecas = quantidade_pecas * valor_base
        else:
            # Se for mais de 1000, calcula qual é o novo valor da unidade COM o desconto
            valor_com_desconto = valor_base - (valor_base * desconto)
            
            # Cobra o valor integral das primeiras 1000 peças + o valor descontado apenas das peças excedentes
            valor_frete_pecas = (1000 * valor_base) + ((quantidade_pecas - 1000) * valor_com_desconto)

    # Soma todas as variáveis calculadas para encontrar o custo total da viagem
    total_frete = taxa_rastreamento + valor_frete_pecas + valor_frete_km


    # --- SAÍDA DE DADOS ---
    
    # print("\n") exibe uma linha em branco para separar os resultados no terminal
    print("\n")
    
    # O 'f' antes das aspas indica uma F-String (permite inserir variáveis direto no texto dentro de {}).
    # O comando ':.2f' formata o número para ter exatamente 2 casas decimais (float).
    print(f"Taxa do rastreamento: R$ {taxa_rastreamento:.2f}")
    print(f"Valor do frete pelas peças: R$ {valor_frete_pecas:.2f}")
    print(f"Valor do frete por quilômetro: R$ {valor_frete_km:.2f}")
    print(f"Total do frete: R$ {total_frete:.2f}")

# Este bloco verifica se o arquivo está sendo rodado diretamente no terminal.
# Se estiver, ele chama a função main() que criamos lá em cima para o programa começar.
if __name__ == "__main__":
    main()