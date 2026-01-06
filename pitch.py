import librosa
import pyaudio
import numpy as np
import soundfile as sf
import queue
import threading
import time

# Parâmetros do áudio
RATE = 44100  # Taxa de amostragem (samples por segundo)
CHUNK = 1024  # Tamanho do bloco de áudio
CHANNELS = 1  # Número de canais (1 para mono)
FORMAT = pyaudio.paInt16  # Formato do áudio (16-bit)

# Função para alterar o tom sem alterar a velocidade (pitch shifting)
def change_pitch(audio_data, sample_rate, n_steps):
    """Altera o tom de áudio sem alterar a velocidade (pitch shifting)."""
    # Usa o librosa para alterar o tom
    shifted_audio = librosa.effects.pitch_shift(audio_data, sr=sample_rate, n_steps=n_steps)
    return shifted_audio

class reprodutor:# Função para reproduzir áudio em tempo real
    
    def __init__(self) -> None:
        pass

    def iniciar(self, audio_data, sample_rate):
        """Reproduz áudio em tempo real usando pyaudio."""
        # Inicializa o PyAudio
        self.p = pyaudio.PyAudio()

        # Abre o stream de reprodução
        self.stream = self.p.open(format=FORMAT, channels=CHANNELS,
                        rate=sample_rate, output=True,
                        frames_per_buffer=CHUNK)

        # Converte o áudio para int16 para compatibilidade com pyaudio
        audio_data_int16 = np.int16(audio_data / np.max(np.abs(audio_data)) * 32767)  # Normaliza

        # Reproduz o áudio em tempo real, dividindo em blocos (chunks)
        for i in range(0, len(audio_data_int16), CHUNK):
            chunk = audio_data_int16[i:i + CHUNK].tobytes()
            self.stream.write(chunk)

        self.stream.stop_stream()
        self.stream.close()
        self.p.terminate()

    def parar(self):
        self.stream.stop_stream()
        self.stream.close()
        self.p.terminate()

play = reprodutor()

# Função principal
def main(file_path, value, stop_flag):
    while not stop_flag.is_set():
        # Carrega o arquivo MP3 com librosa
        audio_data, sample_rate = librosa.load(file_path, sr=RATE, mono=True)

        # Altera o tom sem alterar a velocidade
        
        audio_data_shifted = change_pitch(audio_data, sample_rate, value)

        # Reproduz o áudio modificado em tempo real
        play.iniciar(audio_data_shifted, sample_rate)

def parar_thead(stop_flag):
    print('parou')
    stop_flag.set()


file_path = "audio_karaoke.mp3"
stop_flag = threading.Event()

thread = threading.Thread(target=main, args=(file_path, 4, stop_flag))

def iniciar(flag, objeto):
    while True:
        value = input('insira 1 pra começar: ')
        if value == "1":
            thread.start()
        else:
            parar_thead(flag)
            objeto.parar()


'''q = queue.Queue()

# Caminho para o arquivo MP3

# Número de semitons para alterar o tom (positivo para aumentar, negativo para diminuir)
pitch_steps = 6  # Aumenta o tom em 2 semitons

# Executa o programa
process_thread = threading.Thread(target=main, args=(file_path, q, stop_flag))
process_thread.start()

input_thread = threading.Thread(target=capturar_entrada, args=(q, stop_flag))
input_thread.start()

input_thread.join()
process_thread.join()'''

iniciar(stop_flag, play)


