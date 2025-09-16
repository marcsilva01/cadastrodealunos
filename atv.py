# Sistema de Gerenciamento de Produtos

estoque = {}  # dicionário vazio para começar

def adicionar_produto():
    nome = input("Digite o nome do produto: ")
    preco = float(input("Digite o preço do produto: "))
    quantidade = int(input("Digite a quantidade em estoque: "))
    estoque[nome] = {"preco": preco, "quantidade": quantidade}
    print(f"Produto '{nome}' adicionado com sucesso!\n")

def remover_produto():
    nome = input("Digite o nome do produto que deseja remover: ")
    if nome in estoque:
        del estoque[nome]
        print(f"Produto '{nome}' removido com sucesso!\n")
    else:
        print("Produto não encontrado.\n")

def listar_produtos():
    if estoque:
        print("\n--- Produtos em Estoque ---")
        for nome, info in estoque.items():
            print(f"Nome: {nome} | Preço: R${info['preco']:.2f} | Quantidade: {info['quantidade']}")
        print()
    else:
        print("Estoque vazio.\n")

def atualizar_produto():
    nome = input("Digite o nome do produto que deseja atualizar: ")
    if nome in estoque:
        preco = float(input("Digite o novo preço: "))
        quantidade = int(input("Digite a nova quantidade: "))
        estoque[nome]["preco"] = preco
        estoque[nome]["quantidade"] = quantidade
        print(f"Produto '{nome}' atualizado com sucesso!\n")
    else:
        print("Produto não encontrado.\n")

# Menu principal
while True:
    print("----- MENU -----")
    print("1 - Adicionar produto")
    print("2 - Remover produto")
    print("3 - Listar produtos")
    print("4 - Atualizar produto")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_produto()
    elif opcao == "2":
        remover_produto()
    elif opcao == "3":
        listar_produtos()
    elif opcao == "4":
        atualizar_produto()
    elif opcao == "5":
        print("Saindo do programa...")
        break
    else:
        print("Opção inválida, tente novamente.\n")
