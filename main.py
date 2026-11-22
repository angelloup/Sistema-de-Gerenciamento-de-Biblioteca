acervo = []
def cadastrar():
    titulo = input("Digite o titulo do livro: ")
    autor = input("Digite o autor do livro: ")
    genero = input("Digite o genero do livro: ")
    ano = int(input("Digite o ano do livro: "))
    status = input("Digite o status do livro (disponível ou não para aluguel): ")
    newbook = {
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "ano": ano,
        "status": status
    }
    acervo.append(newbook)

def listar():
    for n in acervo:
        print(f"título: {n['titulo']}")
        print(f"autor: {n['autor']}")
        print(f"genero: {n['genero']}")
        print(f"ano: {n['ano']}")
        print(f"status: {n['status']}")
        print("------------")

def buscar():
    titulo = input("Digite o titulo do livro: ")
    encontrado = False
    for n in acervo:
        if titulo.lower() == n['titulo'].lower():
            print(f"Livro encontrado! ")
            print(f"Livro: {n['titulo']}")
            print(f"Autor: {n['autor']}")
            encontrado = True
            break
    if encontrado == False:
        print("Livro não encontrado")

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
            print("\nLivro excluido com sucesso!")
            input("\nPressione ENTER para voltar ao menu...")
            break
    if encontrado == False:
        print("Livro não encontrado!")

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
    print("8. Exportar relatório")
    print("0. Sair")
    a = int(input())
    if a == 0:
     break
    elif a == 1:
        cadastrar()
    elif a == 2:
        listar()
        input("\nPressione ENTER para voltar ao menu...")
    elif a == 6:
        buscar()
        input("\nPressione ENTER para voltar ao menu...")
    elif a == 3:
        alterar()
    elif a == 4:
        excluir()
