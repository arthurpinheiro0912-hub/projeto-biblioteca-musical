import csv, os, time
from pygame import mixer
from colorama import Fore, init

init(autoreset=True)

# Inicializar mixer do pygame
mixer.init()

#Função que le o arquivo da biblioteca_csv
def lerbiblioteca(arquivo_csv):
    dados = []
    with open(arquivo_csv, 'r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=',')
        for linha in leitor:
            dados.append(linha)
    return dados

#Função que ao ser chamada salva as alterações feitas nos dados para a biblioteca(arquivo_csv)
def salvar_biblioteca(arquivo_csv, dados):
    with open(arquivo_csv, 'w', newline='', encoding='utf-8') as arquivo:
        escritor = csv.DictWriter(arquivo,fieldnames=['id', 'nome', 'artista', 'genero'])
        escritor.writeheader()
        escritor.writerows(dados)

#Função que percorre cada linha dos dados e printa cada uma delas
def listar_musicas(dados):
    print("SUAS MÚSICAS DA BIBLIOTECA:")
    for musica in dados:
        print(f"{Fore.GREEN}{musica}")
    return
 
#Função que printa todas as musicas por genero
def listar_musicas_por_genero(dados):
    #Parte da função responsavel por printar todos os generos disponiveis sem repetilos
    generos = []
    for musica in dados:
        genero = musica["genero"]
        if genero not in generos:
            generos.append(genero)
    print("GÊNEROS DISPONIVEIS:")
    for genero in generos:
        print(genero)

    #Parte da função que o usuario escolhe o genero 
    escolha_genero = input(f"{Fore.YELLOW}Qual gênero deseja olhar? ")
    os.system("cls")

    #Parte caso o genero não seja encontrado
    if escolha_genero not in generos:
        os.system("cls")
        print("Gênero não encontrado.")
        return
     
    #Parte da função que printa todas as musicas conforme o genero que o usuario escolheu
    print(f"Aqui estão todas as músicas do gênero {escolha_genero}:")
    for musica in dados:
        if escolha_genero == musica["genero"]:
            print(musica)

#Função que mostra a musica específica que o usuario digitou caso ela exista
def listar_musica_especifica(dados):
    musica_procurada = input("Qual música deseja achar? ")
    musica_encontrada = False
    for musica in dados:
        if musica_procurada == musica["nome"]:
            print(musica)
            musica_encontrada = True
            break
    
    if musica_encontrada:
        print("Música encontrada com sucesso!")
    else:
        os.system("cls")
        print("Música não encontrada")

#Função responsavel por verificar todos os ids, ver o maior id e cria um id novo(id maior + 1)
def gerar_novo_id(dados):
    if not dados:
        return 1
    
    maior_id = 0
    for musica in dados:
        id_atual = int(musica['id'])
        if id_atual > maior_id:
            maior_id = id_atual
    return maior_id + 1

#Função responsavel por adicionar uma nova musica com id novo nos dados e salvar na biblioteca csv
def adicionar_musica(arquivo_csv, dados):
    novo_id = gerar_novo_id(dados)
    nome = input("Nome da música: ")
    artista = input("Artista: ")
    genero = input("Gênero: ")
    nova_musica = {'id': str(novo_id), 'nome': nome, 'artista': artista, 'genero': genero}
    dados.append(nova_musica)
    salvar_biblioteca(arquivo_csv, dados)

#Função que verifica se o id da musica existe e a remove, organizando os ids do arquivo_csv
def remover_musica(arquivo_csv, dados):
    listar_musicas(dados)
    id_remover = input(f"{Fore.YELLOW}\nQual ID deseja remover? ")
    musica_encontrada = False
    for musica in dados:
        if id_remover == musica["id"]:
            dados.remove(musica)
            musica_encontrada = True
            break

    if musica_encontrada:
        os.system("cls")
        print("Música removida com sucesso!")
    else:
        os.system("cls")
        print("ID não encontrado")

    #Parte que organiza os ids(pega todos os ids que vem dps do id escolhido e diminuiem 1)
    id_escolhido = int(id_remover)
    for musica in dados:
        id_atual = int(musica['id'])
        if id_atual > id_escolhido:
            musica['id'] = str(id_atual - 1)
    salvar_biblioteca(arquivo_csv, dados)

#Função que le o arquivo da playlists_csv
def lerplaylists(arquivo_csv):
    dados_playlist = []
    with open(arquivo_csv, 'r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=',')
        for linha in leitor:
            dados_playlist.append(linha)
    return dados_playlist       

#Função que ao ser chamada salva as alterações feitas nos dados_playlist para a playlists(arquivo_csv)
def salvar_playlists(arquivo_csv, dados_playlist):
    with open(arquivo_csv, 'w', newline='', encoding='utf-8') as arquivo:
        escritor = csv.DictWriter(arquivo,fieldnames=['nome_playlist', 'musicas'])
        escritor.writeheader()
        escritor.writerows(dados_playlist)

#Função que cria uma playlist nova(dicionario)
def criar_playlist(arquivo_csv, dados_playlist, dados):
    nome_playlist = input("Digite o nome da playlist: ").strip()

    #Parte que verifica se ja existe uma playlist com esse nome
    for playlist in dados_playlist:
        if playlist["nome_playlist"] == nome_playlist:
            print("Já existe uma playlist com esse nome.")
            return

    #Lista que vai conter todos os ids das músicas
    lista_musicas_id = []
    listar_musicas(dados)
    print("\nDigite os IDs das músicas que quer adicionar na playlist.")
    print("Quando terminar, digite ENTER sem escrever nada.\n")
    #Lista que vai conter todos os IDs presentes na biblioteca
    ids = []
    #Parte que adiciona todos os IDs na lista ids
    for id in dados:
        ids.append(id['id'])
    while True:
        musica_id = input("ID da música: ").strip()
        #Verifica se o id que o usuario escolheu é um id existente na biblioteca
        if musica_id not in ids and musica_id != '':
            print("ID não encontrado")
        #Verifica se o id ja esta na playlist
        elif musica_id in lista_musicas_id:
            print("Essa música já está na playlist.")
        #Parte que para o loop de adicionar IDs
        elif musica_id == "":
            break
        else:
        #Adiciona o id na lista
            lista_musicas_id.append(musica_id)
    #Se a lista de ids não tiver nenhum id, não cria a playlist
    if len(lista_musicas_id) == 0:
        print("Nenhuma música foi adicionada. Playlist cancelada.")
        return
    #Separa todos os IDs por ; e guarda essa nova lista na variavel musicas_str
    musicas_str = ";".join(lista_musicas_id)
    #Cria o dicionario(playlist)
    playlist_dict = {"nome_playlist": nome_playlist, "musicas": musicas_str}
    #Parte que adiciona a playlist na playlists.csv
    dados_playlist.append(playlist_dict)
    salvar_playlists(arquivo_csv, dados_playlist)
    
    print(f"\nPlaylist '{nome_playlist}' adicionada com sucesso!")

#Função que lista todas as playlists disponíveis
def listar_playlists(dados_playlist):
    #Se não tiver nenhuma playlist criada
    if not dados_playlist:
        print("Nenhuma playlist encontrada.")
        return
    
    #Printa todas as playlists
    print("PLAYLISTS DISPONÍVEIS:")
    for i, playlist in enumerate(dados_playlist, 1):
        print(f"{i} - {playlist['nome_playlist']}")

#Função que mostra as musicas da playlist que o usuario escolher olhar
def entrar_playlist(dados_playlist, dados):
    listar_playlists(dados_playlist)
    
    nome_playlist = input(f"{Fore.YELLOW}\nDigite o NOME da playlist que deseja entrar: ").strip()
    playlist_encontrada = False

    #Parte que printa todas as musicas da playlist
    for playlist in dados_playlist:
        #Verifica se o nome que o usuario digitou é igual ao nome da playlist
        if nome_playlist == playlist["nome_playlist"]:
            playlist_encontrada = True
            #Parte que separa os IDs da playlist e cria uma lista com eles
            musicas_ids = playlist["musicas"].split(";")
            print(f"\nMúsicas na playlist '{nome_playlist}':")
            #Percorre todos os IDs da playlist
            for musica_id in musicas_ids:
                #Percorre todos os IDs da Biblioteca
                for musica in dados:
                    #Verifica se o ID da playlist é igual ao ID da Biblioteca e printa a música conforme o ID
                    if musica_id == musica["id"]:
                        print(f"{Fore.GREEN}{musica}")
            
            while True:
                print(f"{Fore.BLUE}\n1 - Reproduzir música")
                print(f"{Fore.BLUE}2 - Voltar ao menu")
                escolha = input("Escolha: ").strip()
                
                if escolha == "1":
                    id_musica = input("\nDigite o ID da música que deseja reproduzir: ").strip()
                    musica_encontrada = False
                    musica_caminho = None
                    for musica in dados:
                        if id_musica == musica["id"]:
                            musica_encontrada = True
                            print(f"\nReproduzing: {musica['nome']} - {musica['artista']}")
                            # Procura o arquivo de áudio na pasta 'musicas'
                            musica_caminho = f"musicas/{musica['nome']}.mp3"
                            if os.path.exists(musica_caminho):
                                reproduzir_musica(musica_caminho)
                            else:
                                print(f"Arquivo não encontrado: {musica_caminho}")
                                print("Nota: Crie uma pasta 'musicas' e adicione os arquivos .mp3 lá")
                            break
                    if not musica_encontrada:
                        print("ID não encontrado na playlist.")
                elif escolha == "2":
                    break
                else:
                    print("Opção inválida.")
            break

    if not playlist_encontrada:
        os.system("cls")
        print("Playlist não encontrada.")
        input("\nPressione ENTER para continuar...")

#Função para reproduzir uma música usando pygame
def reproduzir_musica(caminho_arquivo):
    try:
        mixer.music.load(caminho_arquivo)
        mixer.music.play()
        print(f"Tocando: {caminho_arquivo}")
        print("Pressione [S] para parar a música")
        
        # Aguarda a música tocar completamente
        while mixer.music.get_busy():
            time.sleep(0.1)
            # Verifica se o usuário quer parar
            if os.name == 'nt':  # Windows
                import msvcrt
                if msvcrt.kbhit():
                    tecla = msvcrt.getch().decode('utf-8', errors='ignore').upper()
                    if tecla == 'S':
                        mixer.music.stop()
                        print("\nMúsica parada.")
                        break
    except Exception as e:
        print(f"Erro ao reproduzir música: {e}")

#Função responsavel por editar uma playlist
def editar_playlist(arquivo_csv, dados_playlist, dados):
    #Lista todas as playlists
    listar_playlists(dados_playlist)
    #Usuario digita o nome da playlist que deseja editar
    nome_playlist = input("\nDigite o nome da playlist que deseja editar: ").strip()

    #Variavel que vai guardar a playlist encontrada
    playlist = None
    #Percorre as playlists e Verifica se o nome digitado existe
    for p in dados_playlist:
        if p["nome_playlist"] == nome_playlist:
            playlist = p
            break

    #se a playlist nao existir
    if not playlist:
        print("Playlist não encontrada.")
        return

    #Menu de edicao da playlist
    while True:
        os.system("cls")
        print(f"{Fore.BLUE}EDITANDO PLAYLIST: {playlist['nome_playlist']}")
        print(f"{Fore.CYAN}1 - Renomear playlist")
        print(f"{Fore.CYAN}2 - Adicionar música")
        print(f"{Fore.CYAN}3 - Remover música")
        print(f"{Fore.CYAN}4 - Voltar")
        escolha = input(f"{Fore.YELLOW}Escolha: ").strip()
    
        if escolha == "1":
            renomear_playlist(playlist, dados_playlist, arquivo_csv)

        elif escolha == "2":
            adicionar_musica_playlist(playlist, dados, arquivo_csv, dados_playlist)

        elif escolha == "3":
            remover_musica_playlist(playlist, dados, arquivo_csv, dados_playlist)

        elif escolha == "4":
            break
        else:
            print("Opção inválida.")
            time.sleep(1)


#Função que renomeia uma playlist existente
def renomear_playlist(playlist, dados_playlist, arquivo_csv):
    #novo nome da playlist
    novo_nome = input("Novo nome da playlist: ").strip()

    #Vê se ja existe uma playlist com esse nome
    for p in dados_playlist:
        if p["nome_playlist"] == novo_nome:
            print("Já existe uma playlist com esse nome.")
            time.sleep(1)
            return

    #muda o nome da playlist
    playlist["nome_playlist"] = novo_nome
    #Salva as alteracoes no arquivo playlists.csv
    salvar_playlists(arquivo_csv, dados_playlist)
    print("Playlist renomeada com sucesso!")
    time.sleep(1)


#Função que adiciona musicas em uma playlist existente
def adicionar_musica_playlist(playlist, dados, arquivo_csv, dados_playlist):
    listar_musicas(dados)

    #Lista com todos os IDs existentes na biblioteca
    ids_biblioteca = [m["id"] for m in dados]
    #Lista com os IDs das musicas da playlist
    ids_playlist = playlist["musicas"].split(";") if playlist["musicas"] else []

    #Loop para adicionar varias musicas
    while True:
        musica_id = input("Digite o ID da música (ENTER para sair): ").strip()

        #Se o usuario apertar enter ele sai do loop
        if musica_id == "":
            break
        #Verifica se o ID existe na biblioteca
        elif musica_id not in ids_biblioteca:
            print("ID não existe na biblioteca.")
        #Verifica se a musica ja esta na playlist
        elif musica_id in ids_playlist:
            print("Essa música já está na playlist.")
        #Coloca a musica na playlist
        else:
            ids_playlist.append(musica_id)
            print("Música adicionada!")

    #Atualiza a lista de musicas da playlist
    playlist["musicas"] = ";".join(ids_playlist)
    #Salva as alteracoes no arquivo playlists.csv
    salvar_playlists(arquivo_csv, dados_playlist)
    time.sleep(1)


#Função responsavel por remover musicas de uma playlist existente
def remover_musica_playlist(playlist, dados, arquivo_csv, dados_playlist):
    #Lista com os IDs das musicas da playlist
    ids_playlist = playlist["musicas"].split(";")

    #Printa as musicas da playlist
    print("MÚSICAS NA PLAYLIST:")
    for musica_id in ids_playlist:
        for musica in dados:
            if musica["id"] == musica_id:
                print(musica)

    #Usuario digita o ID da musica que quer remover
    remover_id = input("\nDigite o ID da música para remover: ").strip()

    #Verifica se o ID ta na playlist
    if remover_id in ids_playlist:
        ids_playlist.remove(remover_id)
        #Atualiza a playlist sem a musica removida
        playlist["musicas"] = ";".join(ids_playlist)
        #Salva as alteracoes no arquivo das playlist
        salvar_playlists(arquivo_csv, dados_playlist)
        print("Música removida com sucesso")
    else:
        print("ID não encontrado na playlist.")

    time.sleep(1)
