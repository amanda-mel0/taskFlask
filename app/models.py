class Student:
    def __init__(self, nome: str, email: str, idade: int, sexo: str, matricula: str, cpf: str):
        self.nome = nome
        self.email = email
        self.idade = idade
        self.sexo = sexo
        self.matricula = matricula
        self.cpf = cpf

    def getInfo(self):
        return {
            "nome": self.nome,
            "email": self.email,
            "idade": self.idade,
            "sexo": self.sexo,
            "matricula": self.matricula,
            "cpf": self.cpf
        }
