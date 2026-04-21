import Pessoa
class Leito:
    pessoas: Pessoa
    barcoAtracado: bool
    estaCheio: bool
    def __init__ (self, atracado: bool, cheio: bool, pessoas: Pessoa):
        self.pessoas = pessoas
        self.barcoAtracado = atracado
        self.estaCheio = cheio