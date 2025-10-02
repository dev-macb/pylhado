"""
Configurações e constantes da aplicação
"""

import os
from pathlib import Path


class Configuracao:
    """ Configuração da aplicação """
    
    # Informações da aplicação
    NOME_APP = "Pylhado"
    VERSAO = "2.0.0"
    
    # Configurações da janela
    LARGURA_JANELA = 600
    ALTURA_JANELA = 400
    LARGURA_MINIMA = 500
    ALTURA_MINIMA = 350
    
    # Cores - Tema escuro moderno
    COR_PRIMARIA = "#2563EB"          # Azul
    COR_PRIMARIA_HOVER = "#3B82F6"
    COR_SUCESSO = "#10B981"           # Verde
    COR_PERIGO = "#EF4444"            # Vermelho
    COR_AVISO = "#F59E0B"             # Laranja
    
    COR_FUNDO_ESCURO = "#1F2937"      # Cinza escuro
    COR_FUNDO_MEDIO = "#374151"       # Cinza médio
    COR_FUNDO_CLARO = "#4B5563"       # Cinza claro
    
    COR_TEXTO_PRIMARIO = "#F9FAFB"    # Quase branco
    COR_TEXTO_SECUNDARIO = "#D1D5DB"  # Cinza claro
    COR_TEXTO_SUAVE = "#9CA3AF"       # Cinza suave
    
    # Fontes
    FAMILIA_FONTE = "Segoe UI"
    FONTE_TITULO = (FAMILIA_FONTE, 16, "bold")
    FONTE_SUBTITULO = (FAMILIA_FONTE, 12, "bold")
    FONTE_CORPO = (FAMILIA_FONTE, 10)
    FONTE_PEQUENA = (FAMILIA_FONTE, 9)
    
    # Caminhos
    DIRETORIO_BASE = Path(__file__).parent.parent.parent
    DIRETORIO_RECURSOS = DIRETORIO_BASE / "assets"
    DIRETORIO_DOWNLOADS = Path.home() / "Downloads" / "Pylhado"
    
    # Configurações de download
    QUALIDADE_VIDEO_PADRAO = "720p"
    FORMATO_AUDIO_PADRAO = "mp3"
    FORMATOS_VIDEO = ["mp4", "webm", "mkv"]
    FORMATOS_AUDIO = ["mp3", "m4a", "wav"]
    QUALIDADES_VIDEO = ["1080p", "720p", "480p", "360p"]
    
    @classmethod
    def garantir_diretorios(cls):
        """Garante que os diretórios necessários existam"""
        cls.DIRETORIO_DOWNLOADS.mkdir(parents=True, exist_ok=True)
        cls.DIRETORIO_RECURSOS.mkdir(parents=True, exist_ok=True)
