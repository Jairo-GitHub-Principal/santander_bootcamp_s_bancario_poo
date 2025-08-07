from conta import Conta
class Menu:
    menu_main = """
    [1] acesso a cntas cadastradas
    [2] cadastrar contas e clientes
    [3] listar clientes e contas
    [4] sair
    =>"""
    # menu de opções  para operações de contas ja cadastradas
    menu1 = """
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair
    => """
    #menu para cadastrar contas e clientes
    menu2 = """
    [u] cadastrar cliente
    [c] criar conta 
    [q] sair
    =>"""
    menu3 = """
    [l] listar clientes
    [lc] listar contas
    [q] sair
    =>"""
    

    
    def menu_principal(self):    

        while True:
            opcao_main = input(Menu.menu_main)
          

            if opcao_main == "1":  # acessa as contas cadastradas

                conta_num = int(input("digite o numero da conta que deseja acessar: \n"))

                if Conta.achar_conta(conta_num) is None: # verifica se a conta existe caso não: conta naõ encontarada
                    print("conta nao encontrada")

                else:  #se conta existe entra no while abaiso

                    while True:  

                
                        opcao = input(Menu.menu1)

                        if opcao == "d": # ação de depositar
                           print("depositar")

                        elif opcao == "s": # ação de sacar
                            print("sacar")

                        elif opcao == "e": # ação de extrato        
                            print("extrato")

                        elif opcao == "q": # ação de sair
                            break

                        else:
                            print("Operação inválida, por favor selecione novamente a operação desejada.")


            elif opcao_main == "2":


                while True:
                    opcao = input(self.menu2)
                    if opcao == "u": # criar cliente
                        nome = input("Informe o nome do cliente: ")
                        data_nasc = input("Informe a data de nascimento do cliente: ")
                        cpf = input("Informe o cpf do cliente: ")
                        while True: # aqui iremos validar o endereço do cliente
                            endereco = input("Informe o endereco do cliente: ")
                            partes = endereco.split("-")
                            if len(partes) == 3 and "/" in partes[2].strip():
                                break
                            else:
                                print("\n Endereço inválido! Siga o formato: rua, número - bairro - cidade/UF\n")
                       
                        print("cadastrar cliente en desenvolvimento")       
                        
                   
                    elif opcao == "c": # criar conta
                      
                       print("criar conta em desenvolvimento")
                   
                    elif opcao == "q":
                        break

                    else:
                        print("Operação inválida, por favor selecione novamente a operação desejada.")    

            elif opcao_main == "3":
                while True:
                    opcao_list = input(self.menu3)
                    if opcao_list == "l": # listar cliente
                       print("listar clientes em desenvolvimento")

                    elif opcao_list == "lc": # listar contas
                       print("listar contas em desenvolvimento")

                    elif opcao_list == "q":
                        break
            elif opcao_main == "4":    
                break

            else:
                print("Operação inválida, por favor selecione novamente a operação desejada.")            

            # print("Operação inválida, por favor selecione novamente a operação desejada.") 


menu = Menu()
menu.menu_principal()