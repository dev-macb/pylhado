import tkinter as tk
from src.app import AplicacaoPylhado


def principal():
    """ Inicializa e executa a aplicação """
    try:
        janela_principal = tk.Tk()
        aplicacao = AplicacaoPylhado(janela_principal)
        janela_principal.mainloop()
        
    except Exception as erro:
        print(f"Erro ao iniciar aplicação: {erro}")
        raise


if __name__ == '__main__':
    principal()