"""
Componentes de interface reutilizáveis
"""

import tkinter as tk
from src.core.configuracao import Configuracao


class BotaoModerno(tk.Button):
    """ Botão estilizado moderno com efeitos hover """
    
    def __init__(self, pai, texto='Botão', comando=None, altura=40):
        self.configuracao = Configuracao()
        
        super().__init__(
            pai,
            text=texto,
            command=comando,
            font=self.configuracao.FONTE_SUBTITULO,
            fg=self.configuracao.COR_TEXTO_PRIMARIO,
            bg=self.configuracao.COR_PRIMARIA,
            activebackground=self.configuracao.COR_PRIMARIA_HOVER,
            activeforeground=self.configuracao.COR_TEXTO_PRIMARIO,
            relief=tk.FLAT,
            cursor='hand2',
            height=2
        )
        
        # Efeitos hover
        self.bind('<Enter>', self._ao_entrar)
        self.bind('<Leave>', self._ao_sair)
        
    def _ao_entrar(self, evento):
        self.configure(bg=self.configuracao.COR_PRIMARIA_HOVER)
        
    def _ao_sair(self, evento):
        self.configure(bg=self.configuracao.COR_PRIMARIA)


class RadioBotaoModerno(tk.Radiobutton):
    """ Botão de rádio estilizado moderno """
    
    def __init__(self, pai, texto='', variable=None, value=''):
        self.configuracao = Configuracao()
        
        super().__init__(
            pai,
            text=texto,
            variable=variable,
            value=value,
            font=self.configuracao.FONTE_CORPO,
            fg=self.configuracao.COR_TEXTO_PRIMARIO,
            bg=self.configuracao.COR_FUNDO_ESCURO,
            activebackground=self.configuracao.COR_FUNDO_ESCURO,
            activeforeground=self.configuracao.COR_TEXTO_PRIMARIO,
            selectcolor=self.configuracao.COR_FUNDO_MEDIO,
            relief=tk.FLAT,
            cursor='hand2'
        )


class EntradaModerna(tk.Entry):
    """ Campo de entrada estilizado moderno com placeholder """
    
    def __init__(self, pai, placeholder='', textvariable=None, **kwargs):
        self.configuracao = Configuracao()
        self.placeholder = placeholder
        self.placeholder_ativo = False
        
        super().__init__(
            pai,
            textvariable=textvariable,
            font=self.configuracao.FONTE_CORPO,
            fg=self.configuracao.COR_TEXTO_PRIMARIO,
            bg=self.configuracao.COR_FUNDO_MEDIO,
            insertbackground=self.configuracao.COR_TEXTO_PRIMARIO,
            relief=tk.FLAT,
            highlightthickness=2,
            highlightbackground=self.configuracao.COR_FUNDO_CLARO,
            highlightcolor=self.configuracao.COR_PRIMARIA,
            **kwargs
        )
        
        if placeholder:
            self.bind('<FocusIn>', self._ao_focar)
            self.bind('<FocusOut>', self._ao_desfocar)
            self._mostrar_placeholder()
            
    def _mostrar_placeholder(self):
        if not self.get():
            self.placeholder_ativo = True
            self.insert(0, self.placeholder)
            self.configure(fg=self.configuracao.COR_TEXTO_SUAVE)
            
    def _ao_focar(self, evento):
        if self.placeholder_ativo:
            self.delete(0, tk.END)
            self.configure(fg=self.configuracao.COR_TEXTO_PRIMARIO)
            self.placeholder_ativo = False
            
    def _ao_desfocar(self, evento):
        if not self.get():
            self._mostrar_placeholder()
            
    def redefinir_placeholder(self):
        """ Redefine o campo para o estado de placeholder """
        self.delete(0, tk.END)
        self._mostrar_placeholder()


class BarraProgresso(tk.Canvas):
    """ Barra de progresso personalizada """
    
    def __init__(self, pai, largura=400, altura=30, **kwargs):
        self.configuracao = Configuracao()
        super().__init__(
            pai,
            width=largura,
            height=altura,
            bg=self.configuracao.COR_FUNDO_MEDIO,
            highlightthickness=0,
            **kwargs
        )
        
        self.largura = largura
        self.altura = altura
        self.progresso = 0
        
        self.retangulo_progresso = self.create_rectangle(
            0, 0, 0, altura,
            fill=self.configuracao.COR_PRIMARIA,
            outline=''
        )
        
        self.texto = self.create_text(
            largura // 2, altura // 2,
            text='0%',
            font=self.configuracao.FONTE_PEQUENA,
            fill=self.configuracao.COR_TEXTO_PRIMARIO
        )
        
    def definir_progresso(self, valor):
        """ Define o valor de progresso (0-100) """
        self.progresso = max(0, min(100, valor))
        nova_largura = (self.largura * self.progresso) / 100
        
        self.coords(self.retangulo_progresso, 0, 0, nova_largura, self.altura)
        self.itemconfig(self.texto, text=f'{int(self.progresso)}%')
        
    def redefinir(self):
        """ Redefine o progresso para 0 """
        self.definir_progresso(0)