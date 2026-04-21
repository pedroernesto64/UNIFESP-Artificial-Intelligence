from Leito import Leito
from Pessoa import Pessoa
from Barco import Barco
from Gerenciador import Gerenciador

g = Gerenciador(
        Leito(False, False, []), # Leito esquerdo
        Leito(True, True, [Pessoa.MIS]*3 + [Pessoa.CAN]*3), # Leito direito
        Barco()
    )

map = {
    "mis": Pessoa.MIS,
    "can": Pessoa.CAN,
    "none": None
}

print("========================================================")

# Executa o jogo enquanto todas as pessoas não estiverem no leito esquerdo
while len(g.e.pessoas) != 6:
    g.status()
    comando = input("Embarque uma ou duas pessoas (Opções: mis, can, none): ").lower().split()
    print("========================================================")
    
    p1 = map.get(comando[0])
    p2 = map.get(comando[1])
    g.moveBarco(p1, p2)
    if g.verificaMaioria():
        exit()


print("Você venceu! Parabéns!")