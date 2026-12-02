################################################################################################## 
#
#                                        ⛏️ DEEP MINER ⛏️
#
##################################################################################################
# Trabalho de Programação Python 1 | Ciesa | 2º Período
# Aluno: Elias Borges
# Data de Última Modificação: 02/12/26

# Importações de Bibliotecas e Afins
import random
import os
from datetime import datetime

# Tuplas: sequencias fixas de nomes e probabilidades, na mesma ordem.
MINERIOS = ("Carvão", "Ferro", "Ouro", "Esmeralda", "Diamante")
CHANCES = (40, 30, 18, 10, 2)

# Dicionario: associa cada nome ao seu valor em pontos.
VALORES = {"Carvão": 10, "Ferro": 20, "Ouro": 50,
           "Esmeralda": 100, "Diamante": 250}
ENERGIA_INICIAL = 100
CUSTO = 10
ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "historico.txt")

# Cores
VERDE = "\033[92m"
OURO = "\033[93m"
VERMELHO = "\033[91m"
RESET = "\033[0m"

# Limpa a tela sempre que a função é chamada
def limpar_tela():
    # Windows usa cls; Linux e macOS usam clear.
    os.system("cls" if os.name == "nt" else "clear")

# Título do Texto
def titulo(texto):
    print(OURO + "=" * 46)
    print(texto.center(46))
    print("=" * 46 + RESET)

# Basicamente é o tutorial do jogo. Primeiro chamamos o limpar tela, em seguida definimos o título com a função de título e então passamos o tutorial.
def mostrar_instrucoes():
    limpar_tela()
    titulo("🤔 COMO JOGAR? 🤔")
    print(f"Você começa com {ENERGIA_INICIAL} de energia.")
    print(f"Cada mineração custa {CUSTO} de energia.")
    print("Você deve retornar com pelo menos um minério antes de zerar a energia.")
    print("Se a energia acabar, você perde todos os pontos... :(")
    print("Você pode consultar o inventário e retornar não gastam energia.")
    print("\nMINÉRIO          CHANCE    PONTOS")
    # for percorre os indices da tupla de minerios.
    for i in range(len(MINERIOS)):
        nome = MINERIOS[i]
        print(f"{nome:16} {CHANCES[i]:>3}% {VALORES[nome]:>9}")
    input("\nPressione ENTER para voltar...")

# Cria o sistema de mineração, adicionando o item no inventário, tirando energia e adicionando pontuação
def minerar(jogador):
    # Sorteio ponderado: os pesos determinam a chance de cada minério.
    nome = random.choices(MINERIOS, weights=CHANCES, k=1)[0]
    # append adiciona um elemento ao final da lista.
    jogador["inventario"].append(nome)
    jogador["energia"] = max(0, jogador["energia"] - CUSTO)
    jogador["pontuacao"] += VALORES[nome]
    return f"Você encontrou {nome}! (+{VALORES[nome]} pontos)"

# Mostra o inventário do jogador, limpando a tema, definindo o título e então aplicando a lógica de inventário
def mostrar_inventario(jogador):
    limpar_tela()
    titulo("🎒 INVENTÁRIO 🎒")
    inventario = jogador["inventario"]
    if not inventario:
        print("Seu inventário está vazio.")
    else:
        print(f"{'MINÉRIO':16} {'QTD':>5} {'PONTOS':>10}")
        for nome in MINERIOS:
            quantidade = inventario.count(nome)
            print(f"{nome:16} {quantidade:>5} {quantidade * VALORES[nome]:>10}")
        print("-" * 46)
        print(f"Total: {len(inventario)} minérios | {jogador['pontuacao']} pontos")
    input("\nPressione ENTER para voltar...")

# Salva o resultado no bloco de texto
def salvar_resultado(jogador, resultado):
    data = datetime.now().strftime("%d/%m/%Y %H:%M")
    # Modo a (append): acrescenta registros sem apagar os anteriores.
    # with fecha automaticamente o arquivo ao terminar.
    try:
        with open(ARQUIVO, "a", encoding="utf-8") as arquivo:
            arquivo.write(f"{data} | {jogador['nome']} | {resultado} | "
                          f"{jogador['pontuacao']}\n")
        return True
    except OSError:
        return False

# Mostra o histórico de gameplay
def mostrar_historico():
    limpar_tela()
    titulo("📃 HISTÓRICO DE PARTIDAS 📃")
    try:
        # Modo r (read): abre o arquivo para leitura.
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            total = 0
            for linha in arquivo:
                if linha.strip():
                    print(linha.strip())
                    total += 1
            print(f"\nPartidas registradas: {total}")
            if total == 0:
                print("Nenhuma partida registrada.")
    except FileNotFoundError:
        print("Nenhuma partida registrada.")
    except (OSError, UnicodeError):
        print("Não foi possível ler o histórico.")
    input("\nPressione ENTER para voltar...")

# Ao clicar em jogar, a função é chamada para iniciar o jogo, e aqui as outras funções são chamadas e a lógica é aplicada.
def jogar():
    limpar_tela()
    titulo("⛏️ NOVA EXPEDIÇÃO ⛏️")
    # while repete a pergunta ate receber um nome valido.
    while True:
        nome = input("Nome do minerador: ").strip()
        if nome and "|" not in nome and nome.isprintable():
            break
        print("Informe um nome válido, sem o caractere |.")

    # Dicionario agrupa os dados; a lista guarda os itens coletados.
    jogador = {"nome": nome, "energia": ENERGIA_INICIAL,
               "pontuacao": 0, "inventario": []}
    mensagem = "Você entrou na mina. Boa sorte!"
    resultado = "DERROTA"

    # Loop da partida: termina ao retornar ou esgotar a energia.
    while jogador["energia"] > 0:
        limpar_tela()
        titulo("💎 EXPLORANDO A MINA 💎")
        energia = jogador["energia"]
        blocos = energia * 10 // ENERGIA_INICIAL
        print(f"Minerador: {nome}")
        print(f"Energia: {energia}/{ENERGIA_INICIAL}")
        cor = VERMELHO if energia <= CUSTO else VERDE
        print(cor + "[" + "#" * blocos + "-" * (10 - blocos) + "]" + RESET)
        print(f"Pontuação: {jogador['pontuacao']}")
        print(f"Minérios: {len(jogador['inventario'])}")
        print("\n" + OURO + mensagem + RESET)
        if energia <= CUSTO:
            print(VERMELHO + "ATENÇÃO: minerar novamente causará derrota!" + RESET)
        print("\n[1] Minerar\n[2] Inventário\n[3] Retornar à superfície")
        opcao = input("\nEscolha: ").strip()

        # Comparar strings evita erros ao digitar letras no menu.
        if opcao == "1":
            mensagem = minerar(jogador)
        elif opcao == "2":
            mostrar_inventario(jogador)
        elif opcao == "3":
            if jogador["inventario"]:
                resultado = "VITÓRIA"
                break
            mensagem = "Colete pelo menos um minério antes de retornar."
        else:
            mensagem = "Opção inválida. Escolha 1, 2 ou 3."

    if resultado == "DERROTA":
        jogador["pontuacao"] = 0

    limpar_tela()
    titulo("EXPEDIÇÃO CONCLUÍDA" if resultado == "VITÓRIA" else "GAME OVER")
    print(f"Minerador: {nome}\nResultado: {resultado}")
    print(f"Minérios encontrados: {len(jogador['inventario'])}")
    print(f"Energia restante: {jogador['energia']}")
    print(f"Pontuação final: {jogador['pontuacao']}")
    if salvar_resultado(jogador, resultado):
        print(VERDE + "Resultado salvo com sucesso!" + RESET)
    else:
        print(VERMELHO + "Não foi possível salvar o resultado." + RESET)
    input("\nPressione ENTER para continuar...")

# Menu Principal.
def menu_principal():
    while True:
        limpar_tela()
        titulo("⛏️ D E E P   M I N E R ⛏️")
        print(OURO + r"""
                 /\       /\
            /\  /  \_/\  /  \
           /  \/       \/    \
          /       _____       \
         /_______/     \_______\
                 |     |
                 |_____|
        """ + RESET)
        print("A fortuna pertence a quem sabe voltar.")
        print("\n[1] Iniciar expedição\n[2] Como jogar")
        print("[3] Histórico de partidas\n[0] Sair")
        print("\nVersão 1.0")
        opcao = input("Escolha: ").strip()
        if opcao == "1":
            jogar()
        elif opcao == "2":
            mostrar_instrucoes()
        elif opcao == "3":
            mostrar_historico()
        elif opcao == "0":
            print("Até a próxima expedição!")
            break
        else:
            input("Opção inválida. Pressione ENTER...")


# Executa o menu apenas quando este arquivo e iniciado diretamente.
if __name__ == "__main__":
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        print("\nJogo encerrado.")
