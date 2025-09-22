class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if type(valor) == str and valor != "":
            self._nome = valor
        else:
            print("Nome inválido")

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, valor):
        if type(valor) == int and valor > 0:
            self._idade = valor
        else:
            print("Idade inválida")