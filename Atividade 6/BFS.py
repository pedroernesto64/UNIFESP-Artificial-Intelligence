from No import No
from Pessoa import Pessoa

class BFS:
    lista:No = []
    visitados:No = []

    def criaNos(this, pai: int):
        this.lista.append(No(this.visitados[pai].estado, pai, (Pessoa.CAN, Pessoa.CAN)))
        this.lista.append(No(this.visitados[pai].estado, pai, (Pessoa.MIS, Pessoa.MIS)))
        this.lista.append(No(this.visitados[pai].estado, pai, (Pessoa.CAN, Pessoa.MIS)))
        this.lista.append(No(this.visitados[pai].estado, pai, (Pessoa.CAN, None)))
        this.lista.append(No(this.visitados[pai].estado, pai, (Pessoa.MIS, None)))
        #print(f"lista[] == {this.lista}")

    def backtrack(this, no):
        sequencia = []
        while no.pai != None:
            sequencia.append(no)
            no = this.visitados[no.pai]
        #sequencia.append(this.visitados[0])

        for item in reversed(sequencia):
            print(item.acao)