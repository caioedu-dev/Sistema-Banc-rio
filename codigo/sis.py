from colorama import Fore, Style, init, Back
import os
c = os.path.join(os.path.dirname(__file__), "saldo.txt")
def menu():
    print('                               ')
    print(Fore.MAGENTA + '==== B A N C O  L I N U X ====' + Style.RESET_ALL)
    print('                              ')
    print(Fore.MAGENTA + '1- ' + Style.RESET_ALL + Back.MAGENTA + 'Ver saldo.' + Style.RESET_ALL )
    print(Fore.MAGENTA + '2- ' + Style.RESET_ALL + Back.MAGENTA + 'Depositar.' + Style.RESET_ALL)
    print(Fore.MAGENTA + '3- ' + Style.RESET_ALL + Back.MAGENTA + 'Sacar' + Style.RESET_ALL)
    print(Fore.MAGENTA + '4- ' + Style.RESET_ALL + Back.MAGENTA + 'Transferir.' + Style.RESET_ALL)
    print(Fore.MAGENTA + '5- ' + Style.RESET_ALL + Back.MAGENTA + 'Histórico.' + Style.RESET_ALL)
    print(Fore.MAGENTA + '6- ' + Style.RESET_ALL + Back.MAGENTA + 'Sair.' + Style.RESET_ALL)
h=[]
while True:
    menu()
    op=input('Qual é a sua opção? ')
    if op == '1':
       with open(c,"r") as arquivo:
           saldo=float(arquivo.read())
           print('Saldo: ', saldo)
           input("\nPressione ENTER para continuar...")

    elif op == '2':
       v=float(input('Digite o valor: '))
       with open(c,"r") as arquivo:
            saldo=float(arquivo.read())
            saldo+= v
       with open(c, 'w') as arquivo:
            arquivo.write(str(saldo))
            print(Fore.GREEN + 'Deposito feito com sucesso.' + Style.RESET_ALL)
            h.append(f'Deposito de {v} recebido.')
    elif op == '6':
       break
    elif op == '3':
        f=float(input('Digite o valor para o saque: '))
        if saldo >= f:
            with open(c,"r") as arquivo:
                saldo=float(arquivo.read())
                saldo-= f
            with open(c, 'w') as arquivo:
                arquivo.write(str(saldo))
            print(Fore.GREEN + 'Saque autorizado !' + Style.RESET_ALL)
            h.append(f'Saque de {f} autorizado.')
        else:
            print(Fore.RED + 'Saldo insuficiente para saque.' + Style.RESET_ALL)
    elif op == '4':
        n=(input('Você deseja trasnferir para a conta de quem: '))
        j=float(input(f'Qual o valor da transferência para a conta de(a) {n}: '))
        if saldo >= j:
            with open(c,"r") as arquivo:
                saldo=float(arquivo.read())
                saldo-= j
            with open(c, 'w') as arquivo:
                arquivo.write(str(saldo))
                print(Fore.GREEN + 'Transferência autorizada !' + Style.RESET_ALL)
                h.append(f'Transferência de {j} feita para {n}, autorizada.')
        else:
            print(Fore.RED + 'Saldo insuficiente para transferência.' + Style.RESET_ALL)
            h.append(f'Transferência de {j} recusada')
    elif op == '5':
        if len(h) == 0:
            print("Nenhuma operação realizada.")
        else:
            print('                               ')
            print(Fore.MAGENTA + '==== H I S T O R Í C O ====' + Style.RESET_ALL)
            print('                              ')
            for operacao in h:
                 print(operacao)

    input("\nPressione ENTER para continuar...")

