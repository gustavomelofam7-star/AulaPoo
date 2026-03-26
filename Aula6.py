class Veiculo:
    def __init__(self, marca):
        self.marca = marca

    def mover(self):
        return "Está se movendo"


class Carro(Veiculo):
    def mover(self):
        return "O carro está dirigindo na estrada"

class Bicicleta(Veiculo):
    def mover(self):
        return "A bicicleta está sendo pedalada"

c = Carro("Honda")
b = Bicicleta("Caloi")

print(c.marca, "->", c.mover())
print(b.marca, "->", b.mover())
#---------------------------------------

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

class Estudante(Pessoa):
    def __init__(self, nome, idade, matricula):
        super().__init__(nome, idade)
        self.matricula = matricula

e = Estudante("Helena", "22", "123456")
print(e.nome, "->", e.matricula, "->", e.idade)
help(e)

#---------------------------------------------

class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def fazer_som(self):
        return "Som genérico de animal"

    def descrever(self):
        return f"eu sou {self.nome}, e tenho {self.idade} ano(s)"

class Cachorro(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.raca = raca

    def fazer_som(self):
        return "VAZA CARALHO"

class gato(Animal):
    pass

scott = Cachorro("Scott", 1, "Salsicha")
print(scott.descrever())
print(scott.fazer_som())
print("raça:", scott.raca)
print()

print("Scott é instancia de Cachorro? ", isinstance(scott, Cachorro))  
print("Scott é instancia de Animal? ", isinstance(scott, Animal))
print("Scott é instancia de Gato? ", isinstance(scott, Gato))   

help(Gato)
