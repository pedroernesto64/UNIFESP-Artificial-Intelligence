from Mundo import Elemts
from Variaveis import TAMANHO
import re

def feedback(elemento, player, x,y):
    if not elemento:
        print(f"Simulador: Você está na posição [{x},{y}] e não percebe nada.")
    else:
        if Elemts.BREEZE in elemento:
            print(f"Simulador: Você está na posição [{x},{y}] e percebe uma brisa.")

        if Elemts.STENCH in elemento:
            print(f"Simulador: Você está na posição [{x},{y}] e percebe um fedor.")

        if Elemts.PIT in elemento:
            print("Simulador: Você caiu em um poço e morreu!")
            player.vivo=False

        if Elemts.WUMPUS in elemento:
            print("Simulador: Você se encontrou com o Wumpus e foi devorado!")
            player.vivo=False

def mudaPosicao(entrada, player):
    numeros = re.findall(r'\d+', entrada)
    x = int(numeros[0])
    y = int(numeros[1])

    if (x!=player.posicao[0] and y!=player.posicao[1]):
        print("Não é possível andar na diagonal. Escolha uma nova posição.")
        return None
    
    if (x>TAMANHO or y>TAMANHO):
        print("Entrada fora dos limites do mundo. Escolha uma nova posição")
        return None

    player.posicao=(x,y)
    
    print ("batata")

    # Verifica se a posição é andável
        # Se for, marca a posição do mapa como lida e muda a posição do player
        # Calcula a direção que ele está virado


def avaliaEntrada(entrada, player):
    if not entrada:
        print("Insira um comando")
        return None
    elif entrada == "Atira":
        player.temFlecha=False
        print("a")
        return True
    elif "Vai para a posição " in entrada:
        return (mudaPosicao(entrada, player))
        return True
    else:
        print("""Comando inválido.\nOs comandos disponíveis são "Atira" e "Vai para a posição [x,y]".""")
        return None