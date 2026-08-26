import dados

def listarlivros():
    print("Lista dos livros")
    for livros in dados.livros:
        print()
        print(f"Livro: {livros['titulo']},Autor: {livros['autor']},Autor: {livros["autor"]},Disponível: {livros["disponibilidade"]}")

def calcularmulta(diasatrasodos=7, valordiario=2):
    return print(), print(f"Sua multa é de {diasatrasodos * valordiario}")

def exibirmenu():
    print("=-=-=-=-=-=-=-=-=-= Biblioteca =-=-=-=-=-=-=-=-=-=")
    print()
    print('1 - Listar Livros')
    print('2 - Calcular Multas')
    print('3 - Sair')