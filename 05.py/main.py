from utils import calcularmulta, exibirmenu, listarlivros

while True:
    exibirmenu()
    opcao = input('Digite a opção desejada:')
    if opcao == '1':
        listarlivros()
    elif opcao == '2':
        calcularmulta()
    elif opcao == '3':
        print()
        print('Volte sempre!.')
        print()
        break
    else:
        print('Não é dificil escolher um número entre 1 a 3.')