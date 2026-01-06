import tkinter as tk
import threading
import pyaudio

class Config_Screen:
    def __init__(self, mestre, funcao_voltar, tela_inicial):
        self.mestre = mestre
        self.funcao_voltar = funcao_voltar
        self.tela_inicial = tela_inicial

        self.itens = []
        self.device_id = 0
        
        # Variável para o Checkbox
        self.loopback_var = tk.BooleanVar(value=False)

        self.create_widgets()

    def create_widgets(self):
        # 1. BOTÃO VOLTAR
        self.btn_voltar = tk.Button(
            self.mestre, text=" < VOLTAR ", 
            font=("Arial", 12, "bold"),
            bg="#F44336", fg="white",
            command=self.return_to_home
        )
        self.btn_voltar.place(x=20, y=20)

        # Titulo da tela
        self.titulo = tk.Label(
            self.mestre, text="DISPOSITIVOS DE ENTRADA",
            font=("Arial", 25, "bold"), bg='#000080', fg='white'
        )
        self.titulo.grid(row=0, pady=(60, 20))

        # 2. CONTAINER PARA CENTRALIZAÇÃO
        self.container_central = tk.Frame(self.mestre, background='#000080')
        self.container_central.grid(row=3, sticky='n')
        self.mestre.grid_columnconfigure(0, weight=1)

        # Frame onde a lista será desenhada
        self.frame_lista = tk.Frame(self.container_central, background='#000080')
        self.frame_lista.pack(expand=True)

        self.add_item()

        # 3. CHECKBOX LOOPBACK (Abaixo da lista)
        self.checkbox_frame = tk.Frame(self.container_central, background='#000080')
        self.checkbox_frame.pack(pady=20)

        self.check_loopback = tk.Checkbutton(
            self.checkbox_frame, 
            text="Loopback",
            variable=self.loopback_var,
            onvalue=True, 
            offvalue=False,
            command=self.toggle_loopback, # Chama a função ao clicar
            font=("Arial", 24, "bold"),
            bg='#000080',
            fg='white',
            selectcolor='#000040', # Cor da caixa quando selecionada
            activebackground='#000080',
            activeforeground='white'
        )
        self.check_loopback.pack()

    def toggle_loopback(self):
        # Obtém o valor atual e printa no terminal
        valor_atual = self.loopback_var.get()
        print(f"Loopback status: {valor_atual}")

    def list_update(self):
        for widget in self.frame_lista.winfo_children():
            widget.destroy()
        
        for idx, item in enumerate(self.itens):
            # --- LÓGICA DE COR ---
            # Verifica se o ID deste item é o ID atualmente selecionado
            esta_selecionado = (item[1] == self.device_id)
            
            cor_fundo = "#D1FFD1" if esta_selecionado else "#F8F8FF"  # Verde claro se selecionado
            texto_botao = "SELECTED" if esta_selecionado else "SELECT"
            cor_botao = "#2E7D32" if esta_selecionado else "#4CAF50" # Verde escuro se selecionado
            # ---------------------

            # Frame do item
            self.frame_item = tk.Frame(
                self.frame_lista, 
                background=cor_fundo, # Aplica a cor de fundo dinâmica
                highlightbackground='black', 
                highlightthickness=2,
                width=600 
            )
            self.frame_item.grid(row=idx, pady=5, padx=10, sticky='ew')
            self.frame_item.grid_propagate(False) 
            self.frame_item.config(height=60)

            self.label_item = tk.Label(
                self.frame_item, text=item[0][:35], 
                font=("Arial", 14, "bold" if esta_selecionado else "normal"), # Negrito se selecionado
                background=cor_fundo # Aplica a cor de fundo dinâmica
            )
            self.label_item.pack(side='left', padx=15, pady=10)

            self.selecionar = tk.Button(
                self.frame_item, text=texto_botao, # Texto dinâmico
                width=15, bg=cor_botao, fg="white", font=("Arial", 10, "bold"),
                command=lambda i=idx: self.change_device(i)
            )
            self.selecionar.pack(side='right', padx=15, pady=10)

    def return_to_home(self):

        # Função que para a reprodução dos vídeos, destrói os widgets e redireciona a tela
        # Entrada: None --> O próprio objeto instanciado
        # Saída: None --> Os widgets são destruídos e a tela é redirecionada

        self.funcao_voltar(self.tela_inicial)

    def add_item(self):
        self.itens = []
        lista_verificacao = []
        self.devices_list = self.list_input_devices()
        for device in self.devices_list:
            if device[0] not in lista_verificacao:
                self.itens.append([device[0], device[1]])
                lista_verificacao.append(device[0])
        self.list_update()

    def change_device(self, index):
        self.device_id = self.itens[index][1]
        print(f"Dispositivo selecionado ID: {self.device_id}")
        # Opcional: mudar cor do botão ou label para indicar seleção
        self.list_update()
        #return self.device_id

    def list_input_devices(self):
        input_list = []
        p = pyaudio.PyAudio()
        for i in range(p.get_device_count()):
            info = p.get_device_info_by_index(i)
            if info['maxInputChannels'] > 0:
                input_list.append([info['name'], i])
        p.terminate()
        return input_list