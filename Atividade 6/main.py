import time
import copy
from Leito import Leito
from Pessoa import Pessoa
from Barco import Barco
from Gerenciador import Gerenciador
from BFS import BFS
from No import No

g = Gerenciador(
        Leito(False, False, []), # Leito esquerdo
        Leito(True, True, [Pessoa.MIS]*3 + [Pessoa.CAN]*3), # Leito direito
        Barco()
    )

bfs = BFS()
# Cria o nó raiz
bfs.visitados.append(No(copy.deepcopy(g), None, None))

# Executa o jogo enquanto todas as pessoas não estiverem no leito esquerdo
while len(g.e.pessoas) != 6:
    indexPai = len(bfs.visitados)-1
    bfs.criaNos(indexPai)
    g = copy.deepcopy(bfs.lista[0].estado)
    # Executar o jogo baseado no lista[0]
    # Recebe feedback
    # Se o comando é inválido ou dá gameover, o nó é excluído
    # Se for ok, é movido para visitado[]
    # Se for win, realiza backtrack

    p1 = bfs.lista[0].acao[0]
    p2 = bfs.lista[0].acao[1]

    # Remove o nó se o comando for inválido
    if not (g.moveBarco(p1, p2)):
        bfs.lista.pop(0)
        print("Removendo nó inválido")

    # Remove o nó se os canibais forem maioria em um leito
    if g.verificaMaioria():
        bfs.lista.pop(0)
        print("Game Over")

    bfs.lista[0].estado = copy.deepcopy(g) # Salva o estado do nó atual
    bfs.visitados.append(bfs.lista[0]) # Marca como visitado. Será o pai da próxima leva de nós
    bfs.lista.pop(0) # Retira da lista de remanescentes

bfs.backtrack(bfs.visitados[len(bfs.visitados)-1])
print("Você venceu! Parabéns!")