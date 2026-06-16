def main():
    # Lista de strings. Assim como em C, usamos índice 0 vazio.
    sistemas = ["", "Windows Server", "Unix", "Linux", "Netware", "Mac OS", "Outro"]
    
    # Cria uma lista de 7 posições, todas inicializadas com o número 0.
    votos = [0] * 7
    total_votos = 0
    
    print("--- ENQUETE: MELHOR SISTEMA OPERACIONAL PARA SERVIDORES ---")
    print("1- Windows Server | 2- Unix | 3- Linux | 4- Netware | 5- Mac OS | 6- Outro")
    print("Digite 0 para encerrar a votação.\n")
    
    # O Python não tem 'do-while'. Usamos um 'while True' (loop infinito) 
    # e usamos o comando 'break' para forçar a saída quando necessário.
    while True:
        # Lê a entrada do teclado e converte imediatamente para inteiro.
        voto_atual = int(input("Digite o número do seu voto: "))
        
        # Condição de saída: se o usuário digitar 0, quebra o laço.
        if voto_atual == 0:
            break
            
        # Verifica se o voto é válido. Em Python podemos encadear: 1 <= voto <= 6.
        if 1 <= voto_atual <= 6:
            # Soma 1 na posição correspondente da lista de votos.
            votos[voto_atual] += 1
            total_votos += 1
        else:
            print("ERRO: Valor inválido! Digite um número entre 1 e 6 (ou 0 para sair).")
            
    print("\n--- RESULTADO FINAL DA ENQUETE ---")
    
    if total_votos > 0:
        # As f-strings formatam texto facilmente. O :<20 alinha à esquerda ocupando 20 espaços.
        print(f"{'Sistema Operacional':<20} | {'Votos':<7} | Percentual")
        print("-" * 49) # Imprime o traço 49 vezes seguidas
        
        # O range(1, 7) gera números de 1 até 6 (o último número é ignorado).
        for i in range(1, 7):
            # No Python a divisão (/) já gera um decimal automaticamente.
            percentual = (votos[i] / total_votos) * 100
            
            # Formata a impressão da linha da tabela.
            print(f"{sistemas[i]:<20} | {votos[i]:<7} | {percentual:.2f} %")
            
        print("-" * 49)
        print(f"Total de votos computados: {total_votos}")
    else:
        print("A enquete foi encerrada sem nenhum voto registrado.")

# Executa o programa se este arquivo for rodado diretamente.
if __name__ == "__main__":
    main()