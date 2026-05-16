from database import criar_tabelas
from interface import AppAtivos

def iniciar_sistema():
    print("[LOG] Validando infraestrutura SQLite local...")
    criar_tabelas()
    
    print("[LOG] Subindo Painel de Controle CustomTkinter...")
    app = AppAtivos()
    app.mainloop()

if __name__ == "__main__":
    iniciar_sistema()