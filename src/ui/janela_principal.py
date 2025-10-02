"""
Janela principal da interface do usuário
"""

import tkinter as tk
from tkinter import ttk
from src.core.configuracao import Configuracao
from src.ui.componentes import BotaoModerno, EntradaModerna, RadioBotaoModerno


class JanelaPrincipal:
    """ Janela principal da aplicação """
    
    def __init__(self, root, on_validar, on_limpar, on_abrir_youtube, on_preferencias, on_sobre, on_sair):
        self.root = root
        self.configuracao = Configuracao()
        
        # Callbacks
        self.on_validar = on_validar
        self.on_limpar = on_limpar
        self.on_abrir_youtube = on_abrir_youtube
        self.on_preferencias = on_preferencias
        self.on_sobre = on_sobre
        self.on_sair = on_sair
        
        # Variáveis
        self.var_url = tk.StringVar()
        self.var_tipo_media = tk.StringVar(value='video')
        self.var_status = tk.StringVar(value='Pronto para download')
        
        self._configurar_janela()
        self._criar_menu()
        self._criar_interface()
        
    def _configurar_janela(self):
        """ Configura a janela principal """
        self.root.title(self.configuracao.NOME_APP)
        self.root.geometry(f"{self.configuracao.LARGURA_JANELA}x{self.configuracao.ALTURA_JANELA}")
        self.root.minsize(self.configuracao.LARGURA_MINIMA, self.configuracao.ALTURA_MINIMA)
        self.root.configure(bg=self.configuracao.COR_FUNDO_ESCURO)
        
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (self.configuracao.LARGURA_JANELA // 2)
        y = (self.root.winfo_screenheight() // 2) - (self.configuracao.ALTURA_JANELA // 2)
        self.root.geometry(f"+{x}+{y}")
        
    def _criar_menu(self):
        """ Cria a barra de menu """
        barra_menu = tk.Menu(self.root, bg='white')
        
        menu_app = tk.Menu(barra_menu, tearoff=0)
        menu_app.add_command(label='Preferências', command=self.on_preferencias)
        menu_app.add_separator()
        menu_app.add_command(label='Sobre Pylhado', accelerator='F1', command=self.on_sobre)
        menu_app.add_separator()
        menu_app.add_command(label='Sair', accelerator='Ctrl+Q', command=self.on_sair)
        
        menu_ferramentas = tk.Menu(barra_menu, tearoff=0)
        menu_ferramentas.add_command(label='Abrir YouTube', command=self.on_abrir_youtube)
        
        barra_menu.add_cascade(label='Aplicativo', menu=menu_app)
        barra_menu.add_cascade(label='Ferramentas', menu=menu_ferramentas)
        
        self.root.config(menu=barra_menu)
        
        self.root.bind('<F1>', lambda e: self.on_sobre())
        self.root.bind('<Control-q>', lambda e: self.on_sair())
        
    def _criar_interface(self):
        """ Cria os elementos principais da interface """
        container_principal = tk.Frame(self.root, bg=self.configuracao.COR_FUNDO_ESCURO)
        container_principal.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self._criar_cabecalho(container_principal)
        self._criar_secao_url(container_principal)
        self._criar_secao_tipo_midia(container_principal)
        self._criar_botao_acao(container_principal)
        tk.Frame(container_principal, bg=self.configuracao.COR_FUNDO_ESCURO, height=20).pack()
        self._criar_barra_status()
        
    def _criar_cabecalho(self, pai):
        """ Cria a seção do cabeçalho """
        frame_cabecalho = tk.Frame(pai, bg=self.configuracao.COR_FUNDO_ESCURO)
        frame_cabecalho.pack(fill=tk.X, pady=(0, 30))
        
        titulo = tk.Label(
            frame_cabecalho,
            text="📥 YouTube Downloader",
            font=self.configuracao.FONTE_TITULO,
            fg=self.configuracao.COR_TEXTO_PRIMARIO,
            bg=self.configuracao.COR_FUNDO_ESCURO
        )
        titulo.pack()
        
        subtitulo = tk.Label(
            frame_cabecalho,
            text="Baixe vídeos e áudios do YouTube com facilidade",
            font=self.configuracao.FONTE_PEQUENA,
            fg=self.configuracao.COR_TEXTO_SUAVE,
            bg=self.configuracao.COR_FUNDO_ESCURO
        )
        subtitulo.pack(pady=(5, 0))
        
    def _criar_secao_url(self, pai):
        """Cria a seção de entrada de URL"""
        frame_url = tk.Frame(pai, bg=self.configuracao.COR_FUNDO_ESCURO)
        frame_url.pack(fill=tk.X, pady=(0, 20))
        
        # Rótulo
        rotulo = tk.Label(
            frame_url,
            text="URL do Vídeo",
            font=self.configuracao.FONTE_SUBTITULO,
            fg=self.configuracao.COR_TEXTO_PRIMARIO,
            bg=self.configuracao.COR_FUNDO_ESCURO
        )
        rotulo.pack(anchor=tk.W, pady=(0, 8))
        
        # Container de entrada
        container_entrada = tk.Frame(frame_url, bg=self.configuracao.COR_FUNDO_ESCURO)
        container_entrada.pack(fill=tk.X)
        
        # Campo de entrada
        self.entrada_url = EntradaModerna(
            container_entrada,
            textvariable=self.var_url,
            placeholder="Cole o link do YouTube aqui..."
        )
        self.entrada_url.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=6)
        
        # Botão limpar MENOR
        botao_limpar = tk.Button(
            container_entrada,
            text="Limpar",
            font=self.configuracao.FONTE_CORPO,
            fg=self.configuracao.COR_TEXTO_SUAVE,
            bg=self.configuracao.COR_FUNDO_MEDIO,
            activebackground=self.configuracao.COR_FUNDO_CLARO,
            activeforeground=self.configuracao.COR_TEXTO_PRIMARIO,
            relief=tk.FLAT,
            cursor='hand2',
            padx=8,  # Reduzido de 15 para 8
            pady=4,  # Reduzido de 8 para 4
            command=self._manipular_limpar
        )
        botao_limpar.pack(side=tk.LEFT, padx=(10, 0))

    def _criar_secao_tipo_midia(self, pai):
        """ Cria a seção de seleção de tipo de mídia """
        frame_midia = tk.Frame(pai, bg=self.configuracao.COR_FUNDO_ESCURO)
        frame_midia.pack(fill=tk.X, pady=(0, 25))
        
        rotulo = tk.Label(
            frame_midia,
            text="Tipo de Mídia",
            font=self.configuracao.FONTE_SUBTITULO,
            fg=self.configuracao.COR_TEXTO_PRIMARIO,
            bg=self.configuracao.COR_FUNDO_ESCURO
        )
        rotulo.pack(anchor=tk.W, pady=(0, 10))
        
        container_radio = tk.Frame(frame_midia, bg=self.configuracao.COR_FUNDO_ESCURO)
        container_radio.pack(fill=tk.X)
        
        radio_video = RadioBotaoModerno(
            container_radio,
            texto="🎥 Vídeo",
            variable=self.var_tipo_media,
            value='video'
        )
        radio_video.pack(side=tk.LEFT, padx=(0, 20))
        
        radio_audio = RadioBotaoModerno(
            container_radio,
            texto="🎵 Áudio",
            variable=self.var_tipo_media,
            value='audio'
        )
        radio_audio.pack(side=tk.LEFT)
        
    def _criar_botao_acao(self, pai):
        """ Cria o botão de ação principal """
        frame_botao = tk.Frame(pai, bg=self.configuracao.COR_FUNDO_ESCURO)
        frame_botao.pack(fill=tk.X, pady=(0, 10))
        
        self.botao_download = BotaoModerno(
            frame_botao,
            texto="Baixar",
            comando=self._manipular_download,
            altura=45
        )
        self.botao_download.pack(fill=tk.X)
        
    def _criar_barra_status(self):
        """ Cria a barra de status """
        frame_status = tk.Frame(
            self.root,
            bg=self.configuracao.COR_FUNDO_MEDIO,
            height=35
        )
        frame_status.pack(side=tk.BOTTOM, fill=tk.X)
        frame_status.pack_propagate(False)
        
        rotulo_status = tk.Label(
            frame_status,
            textvariable=self.var_status,
            font=self.configuracao.FONTE_PEQUENA,
            fg=self.configuracao.COR_TEXTO_SECUNDARIO,
            bg=self.configuracao.COR_FUNDO_MEDIO,
            anchor=tk.W
        )
        rotulo_status.pack(side=tk.LEFT, padx=15, fill=tk.BOTH, expand=True)
        
        rotulo_versao = tk.Label(
            frame_status,
            text=f"v{self.configuracao.VERSAO}",
            font=self.configuracao.FONTE_PEQUENA,
            fg=self.configuracao.COR_TEXTO_SUAVE,
            bg=self.configuracao.COR_FUNDO_MEDIO
        )
        rotulo_versao.pack(side=tk.RIGHT, padx=15)
        
    def _manipular_download(self):
        """ Manipula clique no botão de download """
        url = self.var_url.get().strip()
        tipo_media = self.var_tipo_media.get()
        self.on_validar(url, tipo_media)
        
    def _manipular_limpar(self):
        """ Manipula clique no botão limpar """
        self.var_url.set('')
        self.entrada_url.focus()
        self.on_limpar()
        
    def atualizar_status(self, mensagem):
        """ Atualiza mensagem da barra de status """
        self.var_status.set(mensagem)
        
    def limpar_entrada(self):
        """ Limpa a entrada de URL """
        self.var_url.set('')
        self.entrada_url.redefinir_placeholder()
