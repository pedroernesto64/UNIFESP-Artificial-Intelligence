import random
from enum import Enum, auto
from Mundo import Elemts, Mundo
from Auxiliar import feedback, avaliaEntrada
from Variaveis import TAMANHO

class Direcao(Enum):
    DIREITA="direita"
    ESQUERDA="esquerda"
    CIMA="cima"
    BAIXO="baixo"

class Player:
    direcao=Direcao.DIREITA
    posicao=(1,1)
    temFlecha=True
    vivo=True
    pontuacao=0

mundo=Mundo(TAMANHO)
mundo.visualizaMundo()
player=Player()

while player.vivo==True: 
    
    x=player.posicao[0]
    y=player.posicao[1]
    elemento=mundo.mundo[TAMANHO-x][y-1]
    feedback(elemento, player, x, y)
    entrada=None
    while not entrada:
        entrada=input("Jogador: ")
        entrada=avaliaEntrada(entrada, player)