"""
Interface da janela de download
"""

import os
import platform
import subprocess
import tkinter as tk
from tkinter import messagebox

from src.ui.componentes import BarraProgresso
from src.core.configuracao import Configuracao


class JanelaDownload:
    """ Janela para gerenciar downloads """
    
    def __init__(self, pai, url, tipo_media, downloader, on_completo):
        self.pai = pai
        self.url = url
        self.tipo_media = tipo_media
        self.downloader = downloader
        self.callback_completo = on_completo
        self.configuracao = Configuracao()
        
        self.janela = tk.Toplevel(pai)
        self.janela.title("Download em Progresso")
        self.janela.geometry("500x350")
        self.janela.resizable(False, False)
        self.janela.configure(bg=self.configuracao.COR_FUNDO_ESCURO)
        self.janela.transient(pai)
        self.janela.grab_set()
        
        self.janela.update_idletasks()
        x = (self.janela.winfo_screenwidth() // 2) - (500 // 2)
        y = (self.janela.winfo_screenheight() // 2) - (350 // 2)
        self.janela.geometry(f"+{x}+{y}")
        
        self.var_status = tk.StringVar(value="Obtendo informações do vídeo...")
        self.var_velocidade = tk.StringVar(value="Velocidade: --")
        self.var_tempo_restante = tk.StringVar(value="Tempo restante: --")
        self.caminho_arquivo = None
        
        self._criar_interface()
        self._iniciar_download()
        
    def _criar_interface(self):
        """ Cria a interface da janela de download """
        frame_principal = tk.Frame(self.janela, bg=self.configuracao.COR_FUNDO_ESCURO)
        frame_principal.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        cabecalho = tk.Label(
            frame_principal,
            text="📥 Download em Progresso",
            font=self.configuracao.FONTE_TITULO,
            fg=self.configuracao.COR_TEXTO_PRIMARIO,
            bg=self.configuracao.COR_FUNDO_ESCURO
        )
        cabecalho.pack(pady=(0, 10))
        
        texto_midia = "Vídeo" if self.tipo_media == 'video' else "Áudio"
        icone_midia = "🎥" if self.tipo_media == 'video' else "🎵"
        
        rotulo_midia = tk.Label(
            frame_principal,
            text=f"{icone_midia} Baixando {texto_midia}",
            font=self.configuracao.FONTE_CORPO,
            fg=self.configuracao.COR_TEXTO_SECUNDARIO,
            bg=self.configuracao.COR_FUNDO_ESCURO
        )
        rotulo_midia.pack(pady=(0, 20))
        
        self.barra_progresso = BarraProgresso(frame_principal, largura=440, altura=35)
        self.barra_progresso.pack(pady=(0, 15))
        
        rotulo_status = tk.Label(
            frame_principal,
            textvariable=self.var_status,
            font=self.configuracao.FONTE_CORPO,
            fg=self.configuracao.COR_TEXTO_PRIMARIO,
            bg=self.configuracao.COR_FUNDO_ESCURO
        )
        rotulo_status.pack(pady=(0, 10))
        
        frame_info = tk.Frame(frame_principal, bg=self.configuracao.COR_FUNDO_ESCURO)
        frame_info.pack(fill=tk.X, pady=(0, 20))
        
        rotulo_velocidade = tk.Label(
            frame_info,
            textvariable=self.var_velocidade,
            font=self.configuracao.FONTE_PEQUENA,
            fg=self.configuracao.COR_TEXTO_SUAVE,
            bg=self.configuracao.COR_FUNDO_ESCURO
        )
        rotulo_velocidade.pack(side=tk.LEFT)
        
        rotulo_tempo_restante = tk.Label(
            frame_info,
            textvariable=self.var_tempo_restante,
            font=self.configuracao.FONTE_PEQUENA,
            fg=self.configuracao.COR_TEXTO_SUAVE,
            bg=self.configuracao.COR_FUNDO_ESCURO
        )
        rotulo_tempo_restante.pack(side=tk.RIGHT)
        
        tk.Frame(frame_principal, bg=self.configuracao.COR_FUNDO_ESCURO, height=20).pack()
        
        frame_botoes = tk.Frame(frame_principal, bg=self.configuracao.COR_FUNDO_ESCURO)
        frame_botoes.pack(fill=tk.X)
        
        self.botao_cancelar = tk.Button(
            frame_botoes,
            text="Cancelar",
            font=self.configuracao.FONTE_CORPO,
            fg=self.configuracao.COR_TEXTO_PRIMARIO,
            bg=self.configuracao.COR_FUNDO_MEDIO,
            activebackground=self.configuracao.COR_FUNDO_CLARO,
            activeforeground=self.configuracao.COR_TEXTO_PRIMARIO,
            relief=tk.FLAT,
            cursor='hand2',
            command=self._cancelar_download
        )
        self.botao_cancelar.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.botao_abrir_pasta = tk.Button(
            frame_botoes,
            text="Abrir Pasta",
            font=self.configuracao.FONTE_CORPO,
            fg=self.configuracao.COR_TEXTO_PRIMARIO,
            bg=self.configuracao.COR_SUCESSO,
            activebackground='#059669',
            activeforeground=self.configuracao.COR_TEXTO_PRIMARIO,
            relief=tk.FLAT,
            cursor='hand2',
            command=self._abrir_pasta,
            state=tk.DISABLED
        )
        self.botao_abrir_pasta.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 0))
        
    def _iniciar_download(self):
        """ Inicia o processo de download """
        caminho_saida = self.configuracao.DIRETORIO_DOWNLOADS
        qualidade = self.configuracao.QUALIDADE_VIDEO_PADRAO if self.tipo_media == 'video' else self.configuracao.FORMATO_AUDIO_PADRAO
        
        self.downloader.download(
            url=self.url,
            media_type=self.tipo_media,
            quality=qualidade,
            output_path=caminho_saida,
            progress_callback=self._ao_progresso,
            complete_callback=self._ao_completar
        )
        
    def _ao_progresso(self, info):
        """ Manipula atualizações de progresso """
        progresso = info.get('progress', 0)
        velocidade = info.get('speed', '--')
        tempo_restante = info.get('eta', '--')
        
        self.barra_progresso.definir_progresso(progresso)
        self.var_status.set(f"Baixando... {int(progresso)}%")
        self.var_velocidade.set(f"Velocidade: {velocidade}")
        
        # Arredondar tempo restante se for numérico
        if isinstance(tempo_restante, (int, float)):
            tempo_arredondado = int(tempo_restante)
            self.var_tempo_restante.set(f"Tempo restante: {tempo_arredondado}s")
        else:
            # Se já for string, usar como está
            self.var_tempo_restante.set(f"Tempo restante: {tempo_restante}")
        
    def _ao_completar(self, info):
        """ Manipula conclusão do download """
        status = info.get('status')
        
        if status == 'complete':
            self.caminho_arquivo = info.get('filepath')
            nome_arquivo = info.get('filename')
            
            self.barra_progresso.definir_progresso(100)
            self.var_status.set(f"✅ Download concluído!")
            self.var_velocidade.set("")
            self.var_tempo_restante.set("")
            
            self.botao_cancelar.configure(
                text="Fechar",
                command=self._fechar_janela
            )
            self.botao_abrir_pasta.configure(state=tk.NORMAL)
            
            messagebox.showinfo(
                "Download Concluído",
                f"Arquivo salvo com sucesso!\n\nLocal: {self.caminho_arquivo}"
            )
            
            if self.callback_completo:
                self.callback_completo()
                
        elif status == 'error':
            erro = info.get('error', 'Erro desconhecido')
            self.var_status.set(f"❌ Erro no download")
            self.var_velocidade.set("")
            self.var_tempo_restante.set("")
            
            messagebox.showerror("Erro no Download", f"Ocorreu um erro:\n{erro}")
            
            self.botao_cancelar.configure(
                text="Fechar",
                command=self._fechar_janela
            )
            
        elif status == 'cancelled':
            self.var_status.set("❌ Download cancelado")
            self.var_velocidade.set("")
            self.var_tempo_restante.set("")
            
    def _cancelar_download(self):
        """ Cancela o download """
        if messagebox.askyesno("Cancelar Download", "Deseja realmente cancelar o download?"):
            self.downloader.cancel_download()
            self._fechar_janela()
            
    def _abrir_pasta(self):
        """ Abre a pasta de downloads """
        pasta = str(self.configuracao.DIRETORIO_DOWNLOADS)
        
        if self.caminho_arquivo and os.path.exists(os.path.dirname(self.caminho_arquivo)):
            pasta = os.path.dirname(self.caminho_arquivo)
        
        if os.path.exists(pasta):
            try:
                sistema = platform.system()
                if sistema == 'Windows':
                    os.startfile(pasta)
                elif sistema == 'Darwin':  # macOS
                    subprocess.run(['open', pasta])
                else:  # Linux
                    subprocess.run(['xdg-open', pasta])
            except Exception as e:
                messagebox.showerror("Erro", f"Não foi possível abrir a pasta:\n{e}")
                
    def _fechar_janela(self):
        """ Fecha a janela de download """
        self.janela.destroy()