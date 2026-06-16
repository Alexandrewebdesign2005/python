# Importa a biblioteca nativa do Python responsável por gerar valores aleatórios.
import random

# Definindo a função principal do jogo.
def main():
    
    # Cria uma lista (equivalente ao vetor em C) contendo as palavras.
    # O primeiro item é uma string vazia "" para ocupar a posição 0.
    opcoes = ["", "Pedra", "Papel", "Tesoura"]
    
    # --- ENTRADA DE DADOS E MENU ---
    # Imprime o menu na tela usando aspas triplas (''' ''') que permitem quebrar a linha livremente no código.
    print("""===================================
   JOGO: PEDRA, PAPEL E TESOURA
===================================
Escolha sua arma:
1 - Pedra
2 - Papel
3 - Tesoura
-----------------------------------""")
    
    # Pede a jogada do usuário. O comando input() lê o texto, e int() converte para número inteiro.
    jogada_usuario = int(input("Digite o numero da sua jogada: "))
    
    # Valida se a entrada está fora do intervalo permitido (menor que 1 ou maior que 3).
    if jogada_usuario < 1 or jogada_usuario > 3:
        print("\nERRO: Jogada inválida. Reinicie o jogo e escolha 1, 2 ou 3.")
        # O comando return vazio encerra a função main() imediatamente.
        return

    # --- PROCESSAMENTO: A JOGADA DO COMPUTADOR ---
    # O Python tem a função randint(1, 3) que já escolhe aleatoriamente um número inteiro entre 1 e 3 (inclusive).
    # Não precisamos usar a lógica matemática de "módulo" (resto da divisão) como fizemos em C.
    jogada_computador = random.randint(1, 3)
    
    # --- EXIBIÇÃO DAS ESCOLHAS ---
    print("\n>>> RESULTADOS:")
    
    # Usamos o número digitado pelo usuário e gerado pelo PC como "índice" para buscar a palavra na lista 'opcoes'.
    print(f"Voce escolheu: {opcoes[jogada_usuario]}")
    print(f"O Computador escolheu: {opcoes[jogada_computador]}\n")
    
    # --- LÓGICA DO VENCEDOR (Regras de Negócio) ---
    # Compara se os valores são iguais (empate).
    if jogada_usuario == jogada_computador:
        print("--- DEU EMPATE! Ninguem se machucou. ---")
        
    # Verifica as condições de vitória do jogador usando "and" e "or".
    elif ((jogada_usuario == 1 and jogada_computador == 3) or 
          (jogada_usuario == 2 and jogada_computador == 1) or 
          (jogada_usuario == 3 and jogada_computador == 2)):
        
        print("--- PARABENS! VOCE VENCEU! ---")
        
    # Se não for empate nem vitória do usuário, o PC ganha.
    else:
        print("--- O COMPUTADOR VENCEU! Mais sorte na proxima vez. ---")
        
    print("===================================")

# Bloco de segurança do Python que verifica se o script está sendo rodado diretamente.
# Se estiver, ele invoca a função main() para o jogo começar.
if __name__ == "__main__":
    main()