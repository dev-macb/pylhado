"""
Controlador principal da aplicação Pylhado
"""

import webbrowser
import tkinter as tk
from tkinter import messagebox

from src.core.configuracao import Configuracao
from src.core.validador_url import ValidadorURL
from src.ui.janela_download import JanelaDownload
from src.ui.janela_principal import JanelaPrincipal
from src.services.downloader_video import DownloaderVideo


class AplicacaoPylhado:
    """ Controlador principal da aplicação """
    
    def __init__(self, root):
        self.root = root
        self.validador = ValidadorURL()
        self.configuracao = Configuracao()
        self.downloader = DownloaderVideo()
        
        self.janela_principal = JanelaPrincipal(
            root,
            on_validar = self.manipular_validacao,
            on_limpar = self.manipular_limpar,
            on_abrir_youtube = self.manipular_abrir_youtube,
            on_preferencias = self.manipular_preferencias,
            on_sobre = self.manipular_sobre,
            on_sair = self.manipular_sair
        )
        
    def manipular_validacao(self, url, tipo_media):
        """ Manipula validação de URL e inicia download """
        self.janela_principal.atualizar_status("Validando URL...")
        valida, mensagem = self.validador.validar_url_youtube(url)
        
        if not valida:
            self.janela_principal.atualizar_status(mensagem)
            messagebox.showerror("URL Inválida", mensagem)
            return
        
        self.janela_principal.atualizar_status("URL válida! Preparando download...")
        
        janela_download = JanelaDownload(
            self.root,
            url = url,
            tipo_media = tipo_media,
            downloader = self.downloader,
            on_completo = lambda: self.janela_principal.atualizar_status("Download concluído!")
        )
        
    def manipular_limpar(self):
        """ Limpa a entrada de URL """
        self.janela_principal.limpar_entrada()
        self.janela_principal.atualizar_status("Pronto para novo download")
        
    def manipular_abrir_youtube(self):
        """ Abre o YouTube no navegador """
        webbrowser.open("https://www.youtube.com")
        
    def manipular_preferencias(self):
        """ Abre janela de preferências """
        messagebox.showinfo("Preferências", "Configurações em desenvolvimento")
        
    def manipular_sobre(self):
        """ Mostra diálogo sobre """
        texto_sobre = f"""Pylhado v{self.configuracao.VERSAO}

Um downloader simples e eficiente para YouTube.

Baixe vídeos e áudios com facilidade!

© 2025 Pylhado"""
        messagebox.showinfo("Sobre Pylhado", texto_sobre)
        
    def manipular_sair(self):
        """ Encerra a aplicação """
        if messagebox.askokcancel("Sair", "Deseja realmente sair do Pylhado?"):
            self.root.quit()