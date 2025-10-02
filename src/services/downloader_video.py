"""
Gerenciador de download de vídeos com yt-dlp
"""

import threading
import time
from pathlib import Path
import yt_dlp
from src.core.configuracao import Configuracao


class DownloaderVideo:
    """Gerencia downloads de vídeo/áudio do YouTube usando yt-dlp"""
    
    def __init__(self):
        self.configuracao = Configuracao()
        self.configuracao.garantir_diretorios()
        self.download_atual = None
        self.flag_cancelar = False
        self.ydl = None
        
    def obter_info_video(self, url):
        """
        Obtém informações do vídeo usando yt-dlp
        
        Args:
            url (str): URL do vídeo
            
        Returns:
            dict: Informações do vídeo ou None se erro
        """
        try:
            with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
                info = ydl.extract_info(url, download=False)
                
                return {
                    'titulo': info.get('title', 'Título desconhecido'),
                    'duracao': self._formatar_duracao(info.get('duration', 0)),
                    'thumbnail': info.get('thumbnail', None),
                    'formatos_video': self._obter_formatos_video(info),
                    'formatos_audio': self._obter_formatos_audio(info),
                    'tamanho': self._estimar_tamanho(info)
                }
        except Exception as e:
            print(f"Erro ao obter informações: {e}")
            return None
    
    def download(self, url, media_type, quality, output_path, progress_callback=None, complete_callback=None):
        """
        Faz download de vídeo ou áudio usando yt-dlp
        
        Args:
            url (str): URL do vídeo
            media_type (str): 'video' ou 'audio'
            quality (str): Qualidade/formato
            output_path (Path): Diretório de saída
            progress_callback (callable): Callback de progresso
            complete_callback (callable): Callback de conclusão
        """
        self.flag_cancelar = False
        
        def thread_download():
            try:
                # Configurações do yt-dlp
                ydl_opts = self._configurar_opcoes_download(
                    media_type, quality, output_path, progress_callback
                )
                
                with yt_dlp.YoutubeDL(ydl_opts) as self.ydl:
                    if self.flag_cancelar:
                        if complete_callback:
                            complete_callback({
                                'status': 'cancelled',
                                'message': 'Download cancelado antes de iniciar'
                            })
                        return
                    
                    # Executar download
                    info = self.ydl.extract_info(url, download=True)
                    
                    if self.flag_cancelar:
                        if complete_callback:
                            complete_callback({
                                'status': 'cancelled', 
                                'message': 'Download cancelado durante execução'
                            })
                        return
                    
                    # Obter caminho do arquivo baixado
                    caminho_arquivo = self._obter_caminho_arquivo(info, output_path)
                    
                    if complete_callback:
                        complete_callback({
                            'status': 'complete',
                            'filepath': str(caminho_arquivo),
                            'filename': caminho_arquivo.name,
                            'titulo': info.get('title', 'Desconhecido')
                        })
                        
            except Exception as e:
                if complete_callback:
                    complete_callback({
                        'status': 'error',
                        'error': f"Erro no download: {str(e)}"
                    })
        
        # Iniciar download em thread separada
        thread = threading.Thread(target=thread_download, daemon=True)
        thread.start()
        self.download_atual = thread
        
    def _configurar_opcoes_download(self, media_type, quality, output_path, progress_callback):
        """Configura opções do yt-dlp sem necessidade de FFmpeg"""
        opts = {
            'outtmpl': str(output_path / '%(title).100s.%(ext)s'),
            'quiet': False,  # Manter False para ver logs
            'no_warnings': False,
            'restrictfilenames': True,
        }
        
        if progress_callback:
            opts['progress_hooks'] = [self._criar_hook_progresso(progress_callback)]
        
        if media_type == 'video':
            # Usar formatos que já vêm com áudio incluído (evita merge)
            # Estes formatos geralmente já têm áudio e vídeo juntos
            if quality == '1080p':
                opts['format'] = 'best[height<=1080]'  # Melhor formato até 1080p
            elif quality == '720p':
                opts['format'] = 'best[height<=720]'   # Melhor formato até 720p
            elif quality == '480p':
                opts['format'] = 'best[height<=480]'   # Melhor formato até 480p
            else:  # 360p
                opts['format'] = 'best[height<=360]'   # Melhor formato até 360p
            
            # Priorizar formatos que não precisam de merge
            opts['format_sort'] = ['res:{}'.format(quality[:-1]), 'ext:mp4', 'ext:webm', 'ext:mkv']
            
        else:
            # Para áudio, usar formatos nativos que não precisam de conversão
            if quality == 'm4a':
                opts['format'] = 'bestaudio[ext=m4a]/bestaudio'
            elif quality == 'mp3':
                # Para MP3, ainda precisamos do FFmpeg, então vamos usar m4a como fallback
                opts['format'] = 'bestaudio[ext=m4a]/bestaudio'
                # Se o usuário quiser MP3, vamos renomear o arquivo depois
            else:  # wav
                opts['format'] = 'bestaudio[ext=wav]/bestaudio[ext=m4a]/bestaudio'
        
        print(f"⚙️ Configurações: {opts}")
        return opts
    
    def _criar_hook_progresso(self, progress_callback):
        """ Cria hook de progresso para yt-dlp """
        def hook_progresso(d):
            if self.flag_cancelar:
                raise Exception("Download cancelado pelo usuário")
                
            if d['status'] == 'downloading':
                # Calcular progresso percentual
                if d.get('total_bytes'):
                    progresso = (d['downloaded_bytes'] / d['total_bytes']) * 100
                elif d.get('total_bytes_estimate'):
                    progresso = (d['downloaded_bytes'] / d['total_bytes_estimate']) * 100
                else:
                    progresso = 0
                
                velocidade = d.get('speed', 0)
                if velocidade:
                    if velocidade > 1024*1024:
                        velocidade_str = f"{velocidade/1024/1024:.1f} MB/s"
                    elif velocidade > 1024:
                        velocidade_str = f"{velocidade/1024:.1f} KB/s"
                    else:
                        velocidade_str = f"{velocidade:.1f} B/s"
                else:
                    velocidade_str = '--'
                
                eta = d.get('eta', 0)
                if eta:
                    if eta > 3600:
                        eta_str = f"{eta//3600}h {(eta%3600)//60}m"
                    elif eta > 60:
                        eta_str = f"{eta//60}m {eta%60}s"
                    else:
                        eta_str = f"{eta}s"
                else:
                    eta_str = '--'
                
                progress_callback({
                    'status': 'downloading',
                    'progress': progresso,
                    'speed': velocidade_str,
                    'eta': eta_str
                })
                
            elif d['status'] == 'finished':
                progress_callback({
                    'status': 'processing',
                    'progress': 100,
                    'speed': 'Finalizando...',
                    'eta': '--'
                })
                
        return hook_progresso
    
    def _obter_caminho_arquivo(self, info, output_path):
        """ Obtém o caminho do arquivo baixado """
        if '_filename' in info:
            return Path(info['_filename'])
        else:
            # Tentar encontrar o arquivo mais recente no diretório
            arquivos = list(output_path.glob('*'))
            if arquivos:
                return max(arquivos, key=lambda x: x.stat().st_mtime)
            return output_path / "arquivo_desconhecido"
    
    def _formatar_duracao(self, segundos):
        """Formata duração em segundos para string"""
        if not segundos:
            return "Desconhecido"
        
        horas = segundos // 3600
        minutos = (segundos % 3600) // 60
        segs = segundos % 60
        
        if horas > 0:
            return f"{horas:02d}:{minutos:02d}:{segs:02d}"
        else:
            return f"{minutos:02d}:{segs:02d}"
    
    def _obter_formatos_video(self, info):
        """Extrai formatos de vídeo disponíveis"""
        formatos = set()
        if 'formats' in info:
            for fmt in info['formats']:
                if fmt.get('vcodec') != 'none' and fmt.get('acodec') != 'none':
                    altura = fmt.get('height')
                    if altura:
                        formatos.add(f"{altura}p")
        
        return sorted(formatos, key=lambda x: int(x[:-1]), reverse=True)
    
    def _obter_formatos_audio(self, info):
        """Extrai formatos de áudio disponíveis"""
        return ['mp3', 'm4a', 'wav']  # yt-dlp converte para estes formatos
    
    def _estimar_tamanho(self, info):
        """Estima tamanho do arquivo"""
        if 'filesize' in info and info['filesize']:
            tamanho = info['filesize']
        elif 'filesize_approx' in info and info['filesize_approx']:
            tamanho = info['filesize_approx']
        else:
            return "Tamanho desconhecido"
        
        if tamanho > 1024*1024*1024:
            return f"{tamanho/1024/1024/1024:.1f} GB"
        elif tamanho > 1024*1024:
            return f"{tamanho/1024/1024:.1f} MB"
        elif tamanho > 1024:
            return f"{tamanho/1024:.1f} KB"
        else:
            return f"{tamanho} B"
    
    def cancelar_download(self):
        """ Cancela o download atual """
        self.flag_cancelar = True
        if hasattr(self, 'ydl') and self.ydl:
            try:
                self.ydl.download([])

            except:
                pass