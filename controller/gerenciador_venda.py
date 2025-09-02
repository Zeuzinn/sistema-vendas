# controller/gerenciador_venda
import os
import csv
from models.class_venda import Venda


class GerenciadorVenda:
    def __init__(self, arquivo ="data/vendas.csv"):
        self.arquivo = arquivo
        self.lista_vendas = self.carregar_csv()


    # Salvar arquivo
    def salvar_csv(self):
        # Cria uma pasta se não existir
        os.makedirs("data", exist_ok=True)

        with open(self.arquivo, "w",  newline="", encoding='utf-8') as file_:
            writer = csv.DictWriter(file_, fieldnames=["id", "produto", "quantidade", "preco", "data"])
            writer.writeheader()
        
            for v in self.lista_vendas:
                writer.writerow(v.to_dict())

    # Carrega arquivo
    def carregar_csv(self):
        vendas = []
        
        if os.path.exists(self.arquivo):
            with open(self.arquivo, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
        
                for row in reader:
                    vendas.append(
                        Venda(
                            produto=row["produto"],
                            quantidade=int(row["quantidade"]),
                            preco=float(row["preco"]),
                            data=row["data"],
                            id=int(row["id"])
                        )
                    )
        return vendas

    def add_vendas(self, produto, quantidade, preco):
        vendas = Venda(produto, quantidade, preco)
        self.lista_vendas.append(vendas)
        self.salvar_csv()
        print(f"✅ Venda registrada: {quantidade}x '{produto}' por R${preco:,.2f}")


    def listar_vendas(self):
        if not self.lista_vendas:
            print("❌")
            return
        else:
            for v in self.lista_vendas:
                print(v)
                print('-'* 40)

    def relatorio(self):
        if not self.lista_vendas:
            print("❌")
            return
        
        total_faturado = sum(v.total for v in self.lista_vendas)
        produto_mais_vendido = max(self.lista_vendas, key=lambda v: v.quantidade)
        ticket_medio = total_faturado / len(self.lista_vendas)
        
        print("\n=== RELATÓRIO FINANCEIRO ===")
        print(f"Total faturado: R${total_faturado:,.2f}")
        print(f"Produto mais vendido: {produto_mais_vendido.produto} (Qtd: {produto_mais_vendido.quantidade})")
        print(f"Ticket médio por venda: R${ticket_medio:,.2f}")
        print("="*40)

    
    def remover(self, id_produto: int):
        for venda in self.lista_vendas:
            if str(id_produto) == str(venda.id):  # compara como string
                self.lista_vendas.remove(venda)
                self.salvar_csv()
                print(f"✅ Produto '{venda.produto}' removido com sucesso.\n")
                break
        else:
            print("❌ Nenhum produto encontrado com esse ID.\n")



    def listar_id_produto(self):
        if not self.lista_vendas:
            print("❌")
            return
        else:
            for _id in self.lista_vendas:
                print(f'ID: {_id.id} - Produto: {_id.produto}')
                print('-'* 40)