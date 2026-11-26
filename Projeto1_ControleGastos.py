menu = True
registros = []

while menu:
#Aqui é o menu principal do programa
    print("""=== Controle de Gastos ===
1 - Adicionar Gastos
2 - Listar Gastos
3 - Ver total Gasto
0 - Sair
""")
#O que faz cada menu
    opcao = int(input("Selecione uma das opções: "))

    if opcao == 1:
        print("=== Controle de Gastos ===\n=== Adicionar gasto ===")
        descr = input("Digite a descrição do gasto: ")
        valor = float(input("Digite o valor do gasto: "))
        categ = input("Digite a categoria do gasto: ")

        registros.append({"descricao": descr, "valor": valor, "categoria": categ})

# Opção 2 mostra a lista de todos os gastos inseridos (ideia futura: mostrar os gasto separados por categorias, e mostrar
#o total por categorias)
    elif opcao == 2:
        print(f"=== Controle de Gastos ===\n===Lista de Gastos ===")
        print(f"{'Descrição':<15} {'Valor':^15} {'Categoria':<15}")
        print("-" * 45)
        for r in registros:
            print(f"{r['descricao']:<15}: R$ {r['valor']:^12} - {r['categoria']:<15}")

        sair = input("\nPara voltar ao menu principal digite 'sair': ")
        if sair == 'sair':
            continue

#Mostra o total gasto (ideia futura: remover esse menu e unificar com o menu 1)
    elif opcao == 3:
        total = sum(r['valor'] for r in registros)
        print(f"=== Controle de Gastos ===\n===Total Gasto ===\n Valor: R$ {total:.2f}")
        sair = input("Para voltar ao menu principal digite S: ")
        if sair == 'S':
            continue

    elif opcao == 0:
        menu = False
    else:
        print("Digite um valor existente!")