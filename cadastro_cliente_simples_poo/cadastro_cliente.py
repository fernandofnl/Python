class Pessoa():
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
    
    def get_nome(self):
        return self.nome
    
    def get_idade(self):
        return self.idade
    
    def set_idade(self, new_idade):
        self.idade = new_idade

class Cliente(Pessoa):
    def __init__(self, nome, idade, email, ltv):
        super().__init__(nome, idade)
        self.email = email
        self.ltv = float(ltv)

    def get_email(self):
        return self.email
    
    def get_ltv(self):
        return self.ltv
    
    def set_ltv(self, new_ltv):
        self.ltv = new_ltv

clientes = []

c1 = Cliente("Troy", 36, "xxxaaassseeee@gfdsare.com", 2500)
c2 = Cliente("Kelly", 35, "eeerrraaccca@errescs.com", 1100)

clientes.append(c1)
clientes.append(c2)

soma_ltv = 0

for cliente in clientes:
    print(f"NOME: {cliente.get_nome()} -> LTV: R$ {cliente.get_ltv()}")
    soma_ltv += cliente.get_ltv()

print("-------------")
print(f"Total LTV: R$ {soma_ltv}")
