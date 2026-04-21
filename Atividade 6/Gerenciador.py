from collections import Counter
from Leito import Leito
from Pessoa import Pessoa
from Barco import Barco

class Gerenciador:
    e: Leito
    d: Leito
    b: Barco
    def __init__(this, e: Leito, d: Leito, b: Barco):
        this.e=e
        this.d=d
        this.b=b

    def __verifica(this, p1: Pessoa, p2: Pessoa):
        # Dá erro se não estiver tentando adicionar ninguém
        if p1==p2==None:
            print("Ao menos uma pessoa deve embarcar")
            return(False)
        
        # Verifica se há pessoas suficientes no leito para a operação
        if this.b.leito=="dir":
            disponiveis = Counter(this.d.pessoas)
            necessarios = Counter([p for p in [p1, p2] if p is not None])
            res = not(necessarios - disponiveis)
            if not res: print("Não há pessoas suficientes no leito para essa escolha")
            return res

        # Mesma lógica para o leito esquerdo
        else:
            disponiveis = Counter(this.e.pessoas)
            necessarios = Counter([p for p in [p1, p2] if p is not None])
            res = not(necessarios - disponiveis)
            if not res: print("Não há pessoas suficientes no leito para essa escolha")
            return res

    def __embarca(this, p1: Pessoa, p2: Pessoa):      
        # Adiciona as pessoas ao barco
        this.b.assentos.append(p1)
        this.b.assentos.append(p2)

        # Remove as pessoas adicionadas da lista do leito
        if this.b.leito == "dir":
            this.d.pessoas.remove(p1) if p1 != None else None
            this.d.pessoas.remove(p2) if p2 != None else None
        else:
            this.e.pessoas.remove(p1) if p1 != None else None
            this.e.pessoas.remove(p2) if p2 != None else None

    def moveBarco(this, p1: Pessoa, p2: Pessoa):
        # Verifica se há pessoas suficientes para o movimento
        if this.__verifica(p1, p2):
            this.__embarca(p1, p2)
            if this.b.leito=="dir":
                # Muda de leito
                this.b.leito="esq"
                
                # Adiciona os tripulantes ao leito
                if (p1 is not None): this.e.pessoas.append(p1)
                if (p2 is not None): this.e.pessoas.append(p2)
                
                # Esvazia o barco
                this.b.assentos.pop() if this.b.assentos else None
                this.b.assentos.pop() if this.b.assentos else None

            else:
                this.b.leito="dir"

                if (p1 is not None): this.d.pessoas.append(p1)
                if (p2 is not None): this.d.pessoas.append(p2)
                
                this.b.assentos.pop() if this.b.assentos else None
                this.b.assentos.pop() if this.b.assentos else None
    
    def verificaMaioria(this):
        # Verifica leito direito
        cont = Counter(this.d.pessoas)
        if (cont[Pessoa.CAN] > cont[Pessoa.MIS]) and (cont[Pessoa.MIS] != 0):
            print("Canibais são maioria no lado direito! Game Over!")
            return True        

        # Verifica leito esquerdo
        cont = Counter(this.e.pessoas)
        if (cont[Pessoa.CAN] > cont[Pessoa.MIS]) and (cont[Pessoa.MIS] != 0):
            print("Canibais são maioria no lado esquerdo! Game Over!")
            return True

        return False
    
    def status(this):
        tradutor = {Pessoa.MIS: 'M', Pessoa.CAN: 'C'}

        print(f"Leito atual: {this.b.leito}")
        print(f"Pessoas no leito direito: {[tradutor[p] for p in this.d.pessoas]}")
        print(f"Pessoas no leito esquerdo: {[tradutor[p] for p in this.e.pessoas]}")