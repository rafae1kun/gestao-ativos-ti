import sqlite3

def conectar_banco():
    return sqlite3.connect('ativos.db')

def criar_tabelas():
    conn = conectar_banco()
    cursor = conn.cursor()
    
    # Ativa o suporte a Chaves Estrangeiras no SQLite (obrigatório a cada conexão)
    cursor.execute("PRAGMA foreign_keys = ON;")
    
    # 1. Tabela de Funcionários
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Funcionarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT UNIQUE NOT NULL,
            endereco TEXT NOT NULL
        )
    ''')
    
    # 2. Tabela de Ativos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ativos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            tipo TEXT NOT NULL,
            numero_serie TEXT UNIQUE,
            valor REAL,
            data_aquisicao DATE,
            status TEXT DEFAULT 'Ativo',
            funcionario_id INTEGER,
            FOREIGN KEY (funcionario_id) REFERENCES Funcionarios(id)
        )
    ''')
    
    # 3. Tabela de Configurações (Hardware)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS configuracao (
            id INTEGER PRIMARY KEY,
            tipo TEXT,
            processador TEXT,
            memoria_total TEXT,
            armazenamento INTEGER,
            tipo_armazenamento TEXT,
            tela REAL,
            video TEXT,
            FOREIGN KEY (id) REFERENCES ativos(id) ON DELETE CASCADE
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Sucesso! Tabelas criadas com sucesso.")

if __name__ == "__main__":
    criar_tabelas()