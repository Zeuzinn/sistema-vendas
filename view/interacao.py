# view/interacao.py

from controller.gerenciador_venda import GerenciadorVenda

gerenciador_venda = GerenciadorVenda()


def menu():
    print("\n=== SISTEMA DE VENDAS ===\n")
    print('[1] - Registrar venda')
    print('[2] - Listar')
    print('[3] - Relatório')
    print('[4] - Remover produto')
    print('[0] - Sair')


def cadastrar():
    produto = input('Nome do produto: ').strip().lower()
    if not produto:
        print('ERRO! O nome do produto não pode estar vazio.\n')
        return
    
    valores = _verificar_qtd_preco()
    if valores:
        quantidade, preco = valores
        gerenciador_venda.add_vendas(produto, quantidade, preco)


    # Verificar entradas inválidas e tratar erros.
def _verificar_qtd_preco():
    try:
        quantidade = int(input('Quantidade: '))
        if quantidade <= 0:
            print('ERRO! A QUANTIDADE DEVE SER MAIOR QUE 0.\n')
            return
        
        preco_str = input('Valor (R$): ').strip()

        # Remove pontos e substitui vírgula decimal
        preco_str = preco_str.replace('.', '').replace(',', '.')
        preco = float(preco_str)

    except:
        print('ERRO! DIGITE APENAS NÚMERO.\n')
        return
    
    return quantidade, preco


def remover_produto():
    gerenciador_venda.listar_id_produto()
    try:
        id_produto = int(input('\nInforme o ID do produto que deseja remover: '))    
    except ValueError:
        print('ERRO! O ID é apenas número.\n')
        return
    
    gerenciador_venda.remover(id_produto)


def main():
    while True:
        menu()
        option = input('Escolha uma opção: ')
        print()

        if option == '1':
            cadastrar()
        elif option == '2':
            gerenciador_venda.listar_vendas()
        elif option =='3':
            gerenciador_venda.relatorio()
        elif option =='4':
            remover_produto()
        elif option =='0':
            break