from abc import ABC, abstractmethod # Permite criar classes e métodos abstratos. Maneira própria do pYthon de implementá-las.
from decimal import Decimal
from math import pi, sqrt


# 1. Retangulo e Quadrado

class Retangulo:
    def __init__(self, b: float, h: float):
        self.__b = b
        self.__h = h

    def GetBase(self) -> float:
        return self.__b

    def GetAltura(self) -> float:
        return self.__h

    def CalcArea(self) -> float:
        return self.__b * self.__h

    def CalcDiagonal(self) -> float:
        return sqrt(self.__b ** 2 + self.__h ** 2)

    def ToString(self) -> str:
        return (
            f"Retângulo: base = {self.__b}, altura = {self.__h}, "
            f"área = {self.CalcArea()}, diagonal = {self.CalcDiagonal():.2f}"
        )


class Quadrado(Retangulo):
    def __init__(self, lado: float):
        super().__init__(lado, lado)

    def ToString(self) -> str:
        return (
            f"Quadrado: lado = {self.GetBase()}, "
            f"área = {self.CalcArea()}, diagonal = {self.CalcDiagonal():.2f}"
        )


# 2. Frete e FreteExpresso

class Frete:
    def __init__(self, d: float, p: float):
        self.__distancia = d
        self.__peso = p

    def ValorFrete(self) -> float:
        return self.__distancia * self.__peso * 0.01

    def ToString(self) -> str:
        return (
            f"Frete: distância = {self.__distancia} km, "
            f"peso = {self.__peso} kg, "
            f"valor = R$ {self.ValorFrete():.2f}"
        )


class FreteExpresso(Frete):
    def __init__(self, d: float, p: float, s: Decimal):
        super().__init__(d, p)
        self.__seguro = Decimal(str(s))

    def ValorFrete(self) -> float:
        frete_comum = super().ValorFrete()
        valor_seguro = self.__seguro * Decimal("0.01")
        return float(Decimal(str(frete_comum)) * Decimal("2") + valor_seguro)

    def ToString(self) -> str:
        return (
            f"Frete expresso: distância = {self._Frete__distancia} km, "
            f"peso = {self._Frete__peso} kg, "
            f"seguro = R$ {self.__seguro:.2f}, "
            f"valor = R$ {self.ValorFrete():.2f}"
        )


# 3. Figura3D, Esfera e Cubo

class Figura3D(ABC):
    @abstractmethod
    def GetVolume(self) -> float:
        pass


class Esfera(Figura3D):
    def __init__(self, raio: float):
        self.__raio = raio

    def GetVolume(self) -> float:
        return (4 / 3) * pi * (self.__raio ** 3)

    def ToString(self) -> str:
        return (
            f"Esfera: raio = {self.__raio}, "
            f"volume = {self.GetVolume():.2f}"
        )


class Cubo(Figura3D):
    def __init__(self, lado: float):
        self.__lado = lado

    def GetVolume(self) -> float:
        return self.__lado ** 3

    def ToString(self) -> str:
        return f"Cubo: lado = {self.__lado}, volume = {self.GetVolume():.2f}"


# Program a principall

def main():
    print("EXERCÍCIO 1 - RETÂNGULO E QUADRADO")
    retangulo = Retangulo(5, 3)
    quadrado = Quadrado(4)
    print(retangulo.ToString())
    print(quadrado.ToString())

    print("\nEXERCÍCIO 2 - FRETE")
    frete = Frete(100, 20)
    frete_expresso = FreteExpresso(100, 20, Decimal("5000.00"))
    print(frete.ToString())
    print(frete_expresso.ToString())

    print("\nEXERCÍCIO 3 - FIGURAS 3D")
    esfera = Esfera(3)
    cubo = Cubo(4)
    print(esfera.ToString())
    print(cubo.ToString())


if __name__ == "__main__":
    main()
