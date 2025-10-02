"""
Validador de URLs do YouTube
"""

import re
from urllib.parse import urlparse, parse_qs


class ValidadorURL:
    """ Validador de URLs do YouTube """
    
    PADROES_YOUTUBE = [
        r'(https?://)?(www\.)?youtube\.com/watch\?v=[\w-]+',
        r'(https?://)?(www\.)?youtu\.be/[\w-]+',
        r'(https?://)?(www\.)?youtube\.com/embed/[\w-]+',
        r'(https?://)?(www\.)?youtube\.com/v/[\w-]+',
    ]
    
    def validar_url_youtube(self, url):
        """ Valida se a URL é uma URL válida do YouTube """
        if not url or url.strip() == '':
            return False, "Por favor, insira uma URL"
        
        url = url.strip()
        
        eh_youtube = any(re.match(padrao, url) for padrao in self.PADROES_YOUTUBE)
        
        if not eh_youtube:
            return False, "URL inválida. Por favor, insira um link válido do YouTube"
        
        id_video = self.extrair_id_video(url)
        if not id_video:
            return False, "Não foi possível extrair o ID do vídeo"
        
        return True, f"URL válida! ID do vídeo: {id_video}"
    
    def extrair_id_video(self, url):
        """ Extrai o ID do vídeo de uma URL do YouTube """
        url_analisada = urlparse(url)
        
        if url_analisada.query:
            parametros_consulta = parse_qs(url_analisada.query)
            if 'v' in parametros_consulta:
                return parametros_consulta['v'][0]
        
        partes_caminho = url_analisada.path.strip('/').split('/')
        if partes_caminho:
            id_video = partes_caminho[-1]
            if '?' in id_video:
                id_video = id_video.split('?')[0]
            return id_video
        
        return None
    
    def formato_url_valido(self, url):
        """ Verifica se a URL tem formato válido """
        try:
            resultado = urlparse(url)
            return all([resultado.scheme, resultado.netloc])
        
        except:
            return False