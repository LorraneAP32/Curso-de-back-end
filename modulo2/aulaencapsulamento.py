class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def get_nome(self):
        return self.nome

    def set_preco(self, valor):
        if valor >= 0:
            self.preco = valor
        else:
            print("Valor incorreto")
    
    def _verifica_valor(self, valor):
        return valor >=0        



caneta = Produto("Caneta Azul", 2.50)
caneta.set_preco(-10)
print(caneta.get_nome())