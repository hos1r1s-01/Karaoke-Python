import yt_dlp
import os
import googleapiclient.discovery
import tkinter as tk
from tkinter import ttk
from dotenv import load_dotenv
import customtkinter as ctk
import threading

class Search_Result:
    def __init__(self, search_result) -> None:
        self.video_id=     search_result['id']['videoId']
        self.title=        search_result['snippet']['title']
        self.description=  search_result['snippet']['description']
        self.thumbnails=   search_result['snippet']['thumbnails']['default']['url']

class Search_Response:
    def __init__(self, search_response) -> None:
        self.prev_page_token = search_response.get('prevPageToken')
        self.next_page_token = search_response.get('nextPageToken')

        # items element contain list of videos
        items = search_response.get('items')

        self.search_results = []
        
        for item in items:
            search_result = Search_Result(item)
            self.search_results.append(search_result)

class Video:

    def __init__(self, mestre, troca_de_tela, tela_player, inicializar_karaoke, tela_configuracoes, device_id ):

        # Configuração inicial do CustomTkinter
        #ctk.set_appearance_mode("Light")  # Modos: "Light", "Dark", "System"
        #ctk.set_default_color_theme("blue")  # Temas: "blue", "green", "dark-blue"

        self.troca_de_tela = troca_de_tela
        self.inicializar_karaoke = inicializar_karaoke
        self.tela_player = tela_player
        self.tela_configuracoes = tela_configuracoes
        self.device_id = device_id

        # Criando a janela principal
        self.mestre = mestre
        #self.mestre.geometry("400x500")
        #self.mestre.title("Lista com CustomTkinter")

        # Lista para armazenar itens
        self.itens = []
        
        self.YOUTUBE_DATA_API_KEY = "AIzaSyA9TusYBX5N25xM6By4m7ioJdxovGls0b8"
        self.youtube = googleapiclient.discovery.build(
            serviceName='youtube', 
            version='v3', 
            developerKey=self.YOUTUBE_DATA_API_KEY
            )

        self.create_widgets()

    # -----------------------------------------------------------------------------------------------------------------------

    def create_widgets(self):

        # BOTÃO DE CONFIGURAÇÕES (Canto Superior Direito)
        self.btn_config = tk.Button(
            self.mestre, 
            text=" ⚙ CONFIG ", 
            font=("Arial", 12, "bold"),
            bg="#4F4F4F", 
            fg="white",
            command=self.config_page,
            border=2
        )
        # x=1.0 e anchor='ne' faz com que ele se alinhe à direita da janela
        self.btn_config.place(relx=0.98, y=20, anchor='ne')

        self.karaoke_label = tk.Label(self.mestre, text='KARAOKE', font=('Arial', 80, 'bold'), background='#000080', foreground='#F8F8FF')

        self.karaoke_label = tk.Label(self.mestre, text='KARAOKE', font=('Arial', 80, 'bold'), background='#000080', foreground='#F8F8FF')
        self.karaoke_label.grid(row=0, pady=(15, 0))

        # Campo de entrada de texto
        self.entrada = tk.Entry(self.mestre, font=('Arial', 20), width=100)
        self.entrada.grid(row=1, pady=10, padx=10)
        self.entrada.bind("<Return>", lambda event: ["break", self.botao_adicionar.invoke()])

        # Botão para adicionar itens
        self.botao_adicionar = tk.Button(self.mestre, text="PESQUISAR", command=self.add_item, border=3, width=18, font=('Arial', 15))
        self.botao_adicionar.grid(row=2, pady=10)

        # Frame para exibir a lista
        self.frame_lista = tk.Frame(self.mestre, height=300, background='#000080')
        self.frame_lista.grid(row=3, pady=10, padx=20, sticky='news')
        self.frame_lista.grid_columnconfigure(0, weight=1)

    # -----------------------------------------------------------------------------------------------------------------------

    # Função para atualizar a exibição da lista
    def list_update(self):
        # Remove todos os widgets existentes no frame
        for widget in self.frame_lista.winfo_children():
            widget.destroy()
        
        # Recria a lista de itens
        for idx, item in enumerate(self.itens):
            # Cada item é exibido como um label dentro do frame

            self.frame_item = tk.Frame(self.frame_lista, background='#F8F8FF', highlightbackground='black', highlightthickness=3)
            self.frame_item.grid(row=idx, sticky='ew', pady=5)

            self.label_item = tk.Label(self.frame_item, text=item[0], font=("Arial", 20), background='#F8F8FF')
            self.label_item.pack(side='left', padx=10, pady=5)

            # Botão de excluir ao lado de cada item
            self.selecionar = tk.Button(
                self.frame_item, text="SELECT", width=30, 
                command=lambda i=idx: self.update_status(i)
            )
            self.selecionar.pack(side='right', padx=10, pady=5)

    # -----------------------------------------------------------------------------------------------------------------------

    # Função para adicionar um item à lista
    def add_item(self):

        self.itens = []

        self.query = self.entrada.get() + ' ' + 'karaoke'

        #self.query = self.text_box.get(1.0, "end-1c") #tex tbox string argument

        request = self.youtube.search().list(
            part="snippet", # search by keyword
            maxResults=10,
            q=self.query,
            type='video',   # only include videos, not playlists/channels
        )
        response = request.execute()
        
        self.search_response = Search_Response(response)
        
        for search_result in self.search_response.search_results:
            self.itens.append([search_result.title, search_result.video_id])
        
        self.list_update()

    # -----------------------------------------------------------------------------------------------------------------------

    def update_status(self, index):

        self.frame_status = tk.Frame(self.mestre, background='#000080')
        self.frame_status.grid(row=4)
        
        self.status_label = tk.Label(self.frame_status, text='Seu vídeo vai começar em breve!', font=('Arial', 20), foreground='white', background='#000080')
        self.status_label.pack()

        self.progress = ttk.Progressbar(self.frame_status, orient="horizontal", length=600, mode="determinate")
        self.progress.pack(pady=10)
        threading.Thread(target=self.select_video, args=(index,), daemon=True).start()

    # -----------------------------------------------------------------------------------------------------------------------

    def update_progress(self, d):
        """Atualiza a barra de progresso com base nos dados do callback."""
        if d['status'] == 'downloading':
            downloaded = d.get('downloaded_bytes', 0)
            total = d.get('total_bytes', None) or d.get('total_bytes_estimate', 1)
            
            percent = (downloaded / total) * 100
            self.progress['value'] = percent
                    
        elif d['status'] == 'finished':
            self.progress['value'] = 100

    # -----------------------------------------------------------------------------------------------------------------------

    def select_video(self, index):

        video_link = 'https://www.youtube.com/watch?v={0}'.format(self.itens[index][1])
        
        video_download = threading.Thread(target=self.video_downloader, args=(video_link,), daemon=True)
        audio_download = threading.Thread(target=self.audio_downloader, args=(video_link,), daemon=True)
        
        video_download.start()
        audio_download.start()
        
        video_download.join()
        audio_download.join()
        
        self.next_page()


    # -----------------------------------------------------------------------------------------------------------------------

    def video_downloader(self, video_link):

        # Função que realiza o download do vídeo selecionado
        # Entrada: videolink = Link do vídeo que será baixado
        # Saída: None --> O vídeo é baixado e armazenado na pasta raiz

        ydl_opts ={
            'outtmpl': 'video_karaoke',
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'progress_hooks': [self.update_progress],
            'nocolor': True,
        }

        self.progress['value'] = 0
        
        if os.path.isfile('video_karaoke.mp4'):
            os.remove('video_karaoke.mp4')
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([video_link])

        else:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([video_link])

    # -----------------------------------------------------------------------------------------------------------------------

    def audio_downloader(self, video_link):

        # Função que realiza o download do áudio do vídeo selecionado para análise
        # Entrada: videolink = Link do vídeo que será baixado
        # Saída: None --> O áudio é baixado e armazenado na pasta raiz

        ydl_opts = {
            'outtmpl': 'audio_karaoke',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192', }],
            'progress_hooks': [self.update_progress],
            'nocolor': True,
                }

        if os.path.isfile('audio_karaoke.mp3'):
            os.remove('audio_karaoke.mp3')
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([video_link])
        else:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([video_link])

    # -----------------------------------------------------------------------------------------------------------------------

    def destroy_widgets(self):
        # Remove todos os widgets existentes no frame
        self.frame_status.destroy()
        self.itens = []
        self.list_update()

    # -----------------------------------------------------------------------------------------------------------------------

    def next_page(self):

        # Função para redirecionar à próxima tela do programa
        # Entrada: None --> O próprio objeto instanciado
        # Saída: None --> A tela é redirecionada

        self.inicializar_karaoke(self.device_id)
        threading.Thread(target=self.troca_de_tela, args=(self.tela_player,), daemon=True).start()
        self.destroy_widgets()

    def config_page(self):
        threading.Thread(target=self.troca_de_tela, args=(self.tela_configuracoes,), daemon=True).start()
        try:
            print('Os widgets foram destruidos')
            for widget in self.frame_lista.winfo_children():
                widget.destroy()
        except:
            print('Widgets nao podem ser destruido')
            pass





'''if __name__ == "__main__":

    player = ctk.CTk()
    video_player = Video(player)
    player.mainloop()'''
