# 📊 Sistema de Controle de Vendas (Terminal)

Um **sistema de controle de vendas** simples, criado em Python, para registrar, listar e gerar relatórios financeiros de vendas em um terminal. O sistema usa um arquivo **CSV** para persistir os dados e oferece funcionalidades básicas como cadastro de vendas, visualização de relatórios financeiros e remoção de vendas.

---

## Funcionalidades

- **Registrar Vendas**: Permite cadastrar vendas informando nome do produto, quantidade, preço e data.
- **Listar Vendas**: Visualiza todas as vendas registradas com informações detalhadas.
- **Gerar Relatório Financeiro**:
  - Total faturado
  - Produto mais vendido (por quantidade)
  - Ticket médio por venda
- **Remover Venda**: Exclui uma venda com base no ID do produto.
- **Persistência em Arquivo CSV**: Todos os dados são salvos em um arquivo `vendas.csv` para garantir a persistência entre as execuções do programa.

---

## Como Executar

### 1. **Clone o repositório**
Se você ainda não tem o projeto localmente, clone o repositório:

```bash
git clone https://github.com/Zeuzinn/sistema-vendas.git
cd sistema-vendas-terminal
```

## Menu Interativo

Quando o programa for executado, o seguinte menu será exibido:

```bash
=== SISTEMA DE VENDAS ===

[1] - Registrar venda
[2] - Listar
[3] - Relatório
[4] - Remover produto
[0] - Sair
```

**1. Registrar venda**

Aqui você pode cadastrar uma nova venda, informando o nome do produto, a quantidade e o valor unitário.

**2. Listar vendas**

Exibe todas as vendas registradas, mostrando as informações detalhadas (ID, nome do produto, quantidade, preço, total, data).

**3. Relatório financeiro**

Gera um relatório simples com:

- Total faturado

- Produto mais vendido

- Ticket médio por venda

**4. Remover produto**

Permite remover uma venda existente com base no ID do produto.

**0. Sair**

Fecha o sistema.

---
## 🗂️ Estrutura de Pastas
```
📁 sistema-vendas-terminal/
│
├── main.py                  # Arquivo principal de execução
├── data/
│   └── vendas.csv           # Arquivo CSV com as vendas registradas
│
├── models/
│   └── class_venda.py       # Classe que representa uma venda
│
├── controller/
│   └── gerenciador_venda.py # Lógica de controle das vendas (cadastrar, listar, remover, relatório)
│
└── view/
    └── interacao.py         # Interface de interação com o usuário (menu, inputs)
```
---
## Tecnologias

- **Python 3.x:** Linguagem utilizada no desenvolvimento do sistema.

- **CSV:** Persistência dos dados das vendas.

- **datetime:** Manipulação de datas e horas (para registrar a data da venda).

- **random:** Geração de IDs únicos para cada venda.

- **CLI:** Interface de linha de comando simples e intuitiva

---
## Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou enviar PRs com melhorias, correções ou novas ideias.
