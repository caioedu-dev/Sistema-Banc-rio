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
    elif op == '6':
       break
