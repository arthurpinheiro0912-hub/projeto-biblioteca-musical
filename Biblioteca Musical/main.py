import lib, os, time
from pygame import mixer
from colorama import Fore, init

init(autoreset=True)

def main():
    biblioteca = os.path.join(os.path.dirname(__file__), "biblioteca.csv")
    dados = lib.lerbiblioteca(biblioteca)

    playlists = os.path.join(os.path.dirname(__file__), "playlists.csv")
    dados_playlist = lib.lerplaylists(playlists)

    while True:
        os.system("cls")
        print(f"{Fore.GREEN}----------------------------------------")
        print(f"{Fore.GREEN}SEJA BEM VINDO A SUA BIBLIOTECA MUSICAL!")
        print(f"{Fore.GREEN}----------------------------------------")
        print(f"{Fore.YELLOW}O que deseja fazer?")
        print(f"{Fore.CYAN}1 - Listar músicas")
        print(f"{Fore.CYAN}2 - Adicionar música")
        print(f"{Fore.CYAN}3 - Remover música")
        print(f"{Fore.CYAN}4 - Playlist") 
        print(f"{Fore.CYAN}0 - Sair")
        escolha = int(input(f"{Fore.BLUE}Escolha: "))

        if escolha == 1:
            os.system("cls")
            print(f"{Fore.YELLOW}O que deseja ver?")
            print(f"{Fore.CYAN}1 - Todas as músicas disponiveis")
            print(f"{Fore.CYAN}2 - Músicas por gênero")
            print(f"{Fore.CYAN}3 - Música específica")
            print(f"{Fore.CYAN}4 - Voltar ao menu")
            escolha_vermusica = int(input(f"{Fore.BLUE}Escolha: "))

            if escolha_vermusica == 1:
                while True:
                    os.system("cls")
                    lib.listar_musicas(dados)
                    sair = int(input(f"{Fore.YELLOW}\nDigite 1 para sair da biblioteca: "))
                    if sair == 1:
                        os.system("cls")
                        print(f"{Fore.WHITE}VOLTANDO AO MENU.")
                        time.sleep(1)
                        os.system("cls")
                        print("VOLTANDO AO MENU..")
                        time.sleep(1)
                        os.system("cls")
                        print("VOLTANDO AO MENU...")
                        time.sleep(1)
                        os.system("cls")
                        break
                    elif sair != 1:
                        os.system("cls")
                        
            elif escolha_vermusica == 2:
                while True:
                    os.system("cls")
                    lib.listar_musicas_por_genero(dados)
                    print(f"\n{Fore.CYAN}1 - Voltar a ver os generos")
                    print(f"{Fore.CYAN}2 - Voltar ao menu")
                    sair = int(input(f"\n{Fore.BLUE}Opção: "))
                    if sair == 1:
                        os.system("cls")
                    elif sair == 2:
                        os.system("cls")
                        print(f"{Fore.WHITE}VOLTANDO AO MENU.")
                        time.sleep(1)
                        os.system("cls")
                        print("VOLTANDO AO MENU..")
                        time.sleep(1)
                        os.system("cls")
                        print("VOLTANDO AO MENU...")
                        time.sleep(1)
                        os.system("cls")
                        break
            elif escolha_vermusica == 3:
                while True:
                    os.system("cls")
                    lib.listar_musica_especifica(dados)
                    print(f"\n{Fore.CYAN}1 - Procurar música novamente")
                    print(f"{Fore.CYAN}2 - Voltar ao menu")
                    sair = int(input(f"\n{Fore.BLUE}Opção: "))
                    if sair == 1:
                        os.system("cls")
                    elif sair == 2:
                        os.system("cls")
                        print(f"{Fore.WHITE}VOLTANDO AO MENU.")
                        time.sleep(1)
                        os.system("cls")
                        print("VOLTANDO AO MENU..")
                        time.sleep(1)
                        os.system("cls")
                        print("VOLTANDO AO MENU...")
                        time.sleep(1)
                        os.system("cls")
                        break
            elif escolha_vermusica == 4:
                    os.system("cls")
                    print(f"{Fore.WHITE}VOLTANDO AO MENU.")
                    time.sleep(1)
                    os.system("cls")
                    print("VOLTANDO AO MENU..")
                    time.sleep(1)
                    os.system("cls")
                    print("VOLTANDO AO MENU...")
                    time.sleep(1)
                    os.system("cls")
        elif escolha == 2:
            os.system("cls")
            lib.adicionar_musica(biblioteca, dados)
            os.system("cls")
            print("Música adicionada com sucesso!")
            time.sleep(1)
            os.system("cls")
            print(f"{Fore.WHITE}VOLTANDO AO MENU.")
            time.sleep(1)
            os.system("cls")
            print("VOLTANDO AO MENU..")
            time.sleep(1)
            os.system("cls")
            print("VOLTANDO AO MENU...")
            time.sleep(1)
            os.system("cls")

        elif escolha == 3:
            os.system("cls")
            lib.remover_musica(biblioteca, dados)
            time.sleep(1)
            os.system("cls")
            print(f"{Fore.WHITE}VOLTANDO AO MENU.")
            time.sleep(1)
            os.system("cls")
            print("VOLTANDO AO MENU..")
            time.sleep(1)
            os.system("cls")
            print("VOLTANDO AO MENU...")
            time.sleep(1)
            os.system("cls")

        elif escolha == 4:
            os.system("cls")
            print(f"{Fore.GREEN}-----------------------------")
            print(f"{Fore.GREEN}         PLAYLISTS")
            print(f"{Fore.GREEN}-----------------------------")
            print(f"{Fore.YELLOW}O que deseja fazer?")
            print(f"{Fore.CYAN}1 - Nova playlist")
            print(f"{Fore.CYAN}2 - Entrar na playlist")
            print(f"{Fore.CYAN}3 - Editar playlist")
            print(f"{Fore.CYAN}4 - Voltar ao menu")
            escolha_playlist = int(input(f"{Fore.BLUE}Escolha: "))

            if escolha_playlist == 1:
                os.system("cls")
                lib.criar_playlist(playlists, dados_playlist, dados)
                time.sleep(1)
                os.system("cls")
                print(f"{Fore.WHITE}VOLTANDO AO MENU.")
                time.sleep(1)
                os.system("cls")
                print("VOLTANDO AO MENU..")
                time.sleep(1)
                os.system("cls")
                print("VOLTANDO AO MENU...")
                time.sleep(1)
                os.system("cls")
            elif escolha_playlist == 2:
                os.system("cls")
                lib.entrar_playlist(dados_playlist, dados)
                time.sleep(1)
                os.system("cls")
                print(f"{Fore.WHITE}VOLTANDO AO MENU.")
                time.sleep(1)
                os.system("cls")
                print("VOLTANDO AO MENU..")
                time.sleep(1)
                os.system("cls")
                print("VOLTANDO AO MENU...")
                time.sleep(1)
                os.system("cls")
            elif escolha_playlist == 3:
                os.system("cls")
                lib.editar_playlist(playlists, dados_playlist, dados)
                os.system("cls")
                print(f"{Fore.WHITE}VOLTANDO AO MENU.")
                time.sleep(1)
                os.system("cls")
                print("VOLTANDO AO MENU..")
                time.sleep(1)
                os.system("cls")
                print("VOLTANDO AO MENU...")
                time.sleep(1)
                os.system("cls")
            elif escolha_playlist == 4:
                    os.system("cls")
                    print(f"{Fore.WHITE}VOLTANDO AO MENU.")
                    time.sleep(1)
                    os.system("cls")
                    print("VOLTANDO AO MENU..")
                    time.sleep(1)
                    os.system("cls")
                    print("VOLTANDO AO MENU...")
                    time.sleep(1)
                    os.system("cls")
            
        elif escolha == 0:
            break


if __name__ == '__main__':
    main()