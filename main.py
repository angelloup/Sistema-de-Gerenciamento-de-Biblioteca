import os

ARQUIVO_DADOS = ("biblioteca.txt")

def salvar_livros(livros):
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
        for livro in livros:
            linha = f"{livro['titulo']};{livro['autor']};{livro['genero']};{livro['ano']};{livro['status']}\n"
            f.write(linha)

def adicionar_livro(livro):
    with open(ARQUIVO_DADOS, "a", encoding="utf-8") as f:
        linha = f"{livro['titulo']};{livro['autor']};{livro['genero']};{livro['ano']};{livro['status']}\n"
        f.write(linha)

def carregar_livros():
    livros = []
    if not os.path.exists(ARQUIVO_DADOS):
        return livros
    else:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
            for linha in f:
                dados = linha.strip().split(";")
                if len(dados) == 5:
                    livro = {
                        "titulo": dados[0],
                        "autor": dados[1],
                        "genero": dados[2],
                        "ano": dados[3],
                        "status": dados[4]
                    }
                    livros.append(livro)
        return livros

acervo = carregar_livros() # Mantém a memória no baseada no registro do Arquivo (Yan)

def resultar(lista):
    for n in lista:
        print(f"título: {n['titulo']}")
        print(f"autor: {n['autor']}")
        print(f"genero: {n['genero']}")
        print(f"ano: {n['ano']}")
        print(f"status: {n['status']}")
        print("------------")

def cadastrar():
    titulo = input("Digite o titulo do livro: ")
    autor = input("Digite o autor do livro: ")
    genero = input("Digite o genero do livro: ")
    ano = int(input("Digite o ano do livro: "))
    status = input("Digite o status do livro (Disponível ou Não Disponível): ")
    newbook = {
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "ano": ano,
        "status": status
    }
    acervo.append(newbook) # Adiciona na memória (Yan)
    adicionar_livro(newbook)

def listar():
    if not acervo:
        print("\nNenhum livro cadastrado.")
    else:
        resultar(acervo)

def buscar():
    titulo = input("Digite o titulo do livro: ")
    encontrado = False
    for n in acervo:
        if titulo.lower() == n['titulo'].lower():
            print("\nLivro encontrado!")
            print(f"Título: {n['titulo']}")
            print(f"Autor: {n['autor']}")
            print(f"Gênero: {n['genero']}")
            print(f"Ano: {n['ano']}")
            print(f"Status: {n['status']}")
            encontrado = True
            break
    if not encontrado:
        print("\nLivro não encontrado.")

def alterar():
    titulo = input("Digite o titulo do livro que deseja alterar: ")
    encontrado = False
    for n in acervo:
        if titulo.lower() == n['titulo'].lower():
            n['titulo'] = input("Digite o titulo do livro: ")
            n['autor'] = input("Digite o autor do livro: ")
            n['genero'] = input("Digite o genero do livro: ")
            n['ano'] = int(input("Digite o ano do livro: "))
            n['status'] = input("Digite o status do livro: ")
            encontrado = True
            salvar_livros(acervo) # Atualiza o arquivo txt inteiro após alterar (Yan)
            print("\nLivro alterado com sucesso!")
            break
    if encontrado == False:
        print("Livro não encontrado!")

def excluir():
    titulo = input("Digite o titulo do livro que deseja excluir: ")
    encontrado = False
    for n in acervo:
        if titulo.lower() == n['titulo'].lower():
            acervo.remove(n)
            encontrado = True
            salvar_livros(acervo) # Remove no arquivo txt (Yan)
            print("\nLivro excluido com sucesso!")
            break
    if encontrado == False:
        print("Livro não encontrado!")

def filtrar():
    print("Filtrar por Gênero ou Status:")
    filtro = input().lower()

    if filtro == "genero" or filtro == "gênero":
        livros_genero = []
        print("Qual gênero do livro?")
        genero = input().lower()
        for n in acervo:
            if genero.lower() == n['genero'].lower():
                livros_genero.append(n)
        if livros_genero == []:
            print("Não foram encontrados livros desse gênero")
        else:
            resultar(livros_genero)
    elif filtro == "status":
        livros_status = []
        for n in acervo:
            if "disponivel" == n['status'].lower() or "disponível" == n['status'].lower():
                livros_status.append(n)
        if livros_status == []:
            print("Sem livros disponíveis")
        else:
            resultar(livros_status)
    else:
        print("Opção Inválida")

def estatisticas():
    total_livros = len(acervo)
    if total_livros == 0:
        print("\nNenhum livro cadastrado para gerar estatísticas.")
        return

    # Conta quantos livros contêm "disponível" (ou "disponivel") no status
    disponiveis = sum(1 for n in acervo if "disponivel" in n['status'].lower() or "disponível" in n['status'].lower())
    indisponiveis = total_livros - disponiveis

    print("\n--- ESTATÍSTICAS DO ACERVO ---")
    print(f"Total de livros cadastrados: {total_livros}")
    print(f"Livros disponíveis: {disponiveis}")
    print(f"Livros indisponíveis: {indisponiveis}")
    print("------------------------------")



while True:
    print("---------------------------------------------------------------------")
    print("                      BIBLIOTECA DA RURALINDA                        ")
    print("---------------------------------------------------------------------")
    print("1. Cadastrar um livro")
    print("2. Listar todos os livros")
    print("3. Alterar um livro")
    print("4. Excluir um livro")
    print("5. Filtrar livros")
    print("6. Buscar um livro")
    print("7. estatísticas do acervo")
    print("0. Sair")
    a = int(input())
    if a == 0:
     break
    elif a == 1:
        cadastrar()
        input("\nPressione ENTER para voltar ao menu...")
    elif a == 2:
        listar()
        input("\nPressione ENTER para voltar ao menu...")
    elif a == 3:
        alterar()
        input("\nPressione ENTER para voltar ao menu...")
    elif a == 4:
        excluir()
        input("\nPressione ENTER para voltar ao menu...")
    elif a == 5:
        filtrar()
        input("\nPressione ENTER para voltar ao menu...")
    elif a == 6:
        buscar()
        input("\nPressione ENTER para voltar ao menu...")
    elif a == 7:
        estatisticas()
        input("\nPressione ENTER para voltar ao menu...")

