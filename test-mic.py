import pyaudio

lista = []

p = pyaudio.PyAudio()
print("--- Dispositivos de Entrada Detectados ---")
for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)
    if info['maxInputChannels'] > 0:
        #print(f"ID: {i} | Nome: {info['name']}")
        lista.append([info['name'], i])
p.terminate()

print(lista)