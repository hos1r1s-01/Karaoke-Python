import tkinter as tk
import customtkinter as ctk
from escalas import Tom
from finder import finder
from custom_interface import Video
from custom_player import Video_Player
from custom_karaoke import Karaoke
from config import Config_Screen


def raise_frame(frame):

    # Função para realizar o redirecionamento das telas
    # Entrada: frame --> A instancia da tela que será redirecionada
    # Saída: None --> A tela é redirecionada para o frama desejado

    frame.tkraise()



if __name__ == "__main__":

    # Instancia e personalzação da interface principal
    interface = tk.Tk()
    interface.title('Karaoke')
    #interface.set_appearance_mode("Dark")
    #interface.set_default_color_theme("blue")
    interface.geometry("{0}x{1}".format(interface.winfo_screenwidth(), interface.winfo_screenheight()))
    interface.configure(background='#000080')
    interface.grid_columnconfigure(0, weight=1)

    # Instanciação das telas
    Home = tk.Frame(interface)
    Karaoke_display = tk.Frame(interface)
    Player = tk.Frame(interface)
    Config = tk.Frame(interface)
    
    def instanciar_karaoke(device_id):

        # Função para iniciar instanciar e inicializar o Karaoke
        # Entrada: None
        # Saída: None --> Inicia a reprodução do vídeo e a captação das frequências

        key = finder('audio_karaoke.mp3')
        tom = Tom(key)
        afinador = Karaoke(Karaoke_display, tom.get_frequencias(), raise_frame, Home, device_id)
        afinador.ligar_desligar()
        media_player = Video_Player(Player, raise_frame, Karaoke_display, Home, afinador.ligar_desligar)
        afinador.set_status(media_player.status_button)


    Configurations = Config_Screen(Config, raise_frame, Home)
    Youtube_Search = Video(Home, raise_frame, Player, instanciar_karaoke, Config, Configurations.device_id)

    # Configurar as telas que serão exibidas na interface
    for frame in (Home, Karaoke_display, Player, Config):
        frame.grid(row=0, column=0,sticky='news')
        frame.configure(background='#000080')
        frame.grid_columnconfigure(0, weight=1)

    # Inicialização da aplicação em si
    raise_frame(Home)
    interface.mainloop()
