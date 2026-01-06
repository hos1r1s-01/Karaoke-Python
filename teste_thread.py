import tkinter as tk
import vlc

class VideoApp(tk.Tk):
    def __init__(self, video_path):
        super().__init__()
        self.title("Video Player with Minimum Dimensions")

        # Definir dimensões mínimas da janela
        self.minsize(400, 300)  # Largura mínima de 400px e altura mínima de 300px
        
        # Caminho do vídeo
        self.video_path = video_path
        
        # Instância do VLC
        self.instance = vlc.Instance('--no-xlib')
        self.player = self.instance.media_player_new()

        # Criar o Canvas para exibir o vídeo
        self.canvas = tk.Canvas(self, bg="black")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Vincular o player VLC ao Canvas
        self.player.set_xwindow(self.canvas.winfo_id())  # Para sistemas UNIX
        # No Windows, use:
        # self.player.set_hwnd(self.canvas.winfo_id())
        
        # Carregar o vídeo
        media = self.instance.media_new(self.video_path)
        self.player.set_media(media)

        # Iniciar a reprodução do vídeo
        self.player.play()

        # Ajustar o tamanho do Canvas após 100ms para capturar as dimensões do vídeo
        self.after(100, self.update_video_size)

    def update_video_size(self):
        """Ajusta o tamanho do Canvas com as dimensões do vídeo, mas respeita as dimensões mínimas"""
        video_width = self.player.video_get_width()
        video_height = self.player.video_get_height()
        
        # Definir as dimensões mínimas do Canvas
        min_width = 400
        min_height = 300

        # Ajustar o tamanho do Canvas para o vídeo, mas sem reduzir abaixo da dimensão mínima
        width = max(min_width, video_width)
        height = max(min_height, video_height)

        # Configurar o Canvas para o novo tamanho
        self.canvas.config(width=width, height=height)
        self.player.set_xwindow(self.canvas.winfo_id())  # Atualizar o player com o novo tamanho

if __name__ == "__main__":
    # Caminho para o vídeo a ser exibido
    video_path = "video_karaoke.mp4"

    app = VideoApp(video_path)
    app.mainloop()
