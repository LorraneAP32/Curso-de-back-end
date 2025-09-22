class Circulo:
    def __init__(self, raio):
        self.raio = raio

    @property
    def raio(self):
        return self._raio

    @raio.setter
    def raio(self, valor):
        if type(valor) in [int, float] and valor > 0:
            self._raio = valor
        else:
            print("Raio inválido")

    def calcular_area(self):
        return 3.14 * (self.raio ** 2)

c = Circulo(5)
print("Area: ", c.calcular_area())
c.raio = -2
print('Raio: ', c.raio)
c.raio = 10
