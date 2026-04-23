from Pessoa import Pessoa
from Gerenciador import Gerenciador
class No:
    def __init__(self, estado: Gerenciador, pai: int, acao: tuple[Pessoa, Pessoa]):
        self.estado = estado
        self.pai = pai
        self.acao = acao