# models/class.venda.py

from datetime import datetime
from random import randint

class Venda:

    def __init__(self, produto: str, quantidade: int, preco: float, data = None, id= None):
        self.id = id if id else randint(1000, 9999)
        self.produto = produto
        self.quantidade = quantidade
        self.preco = preco
        self.data = data if data else datetime.now().strftime("%d/%m/%Y")

    # Faz o método virar um atributo sem precisar chamar a função
    @property
    def total(self):
        return self.quantidade * self.preco

    def __str__(self):
        return (f"ID: {self.id} | Produto: {self.produto}\n"
                f"Qtd: {self.quantidade} \n"
                f"Unit: R${self.preco:,.2f} \n"
                f"Total: R${self.total:,.2f} \n"
                f"Data: {self.data}")

    # Método que transforma a venda em dicionário
    def to_dict(self):
        return {
            "id": self.id,
            "produto": self.produto,
            "quantidade": self.quantidade,
            "preco": self.preco,
            "data": self.data
        }