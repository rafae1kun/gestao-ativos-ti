from database import conectar_banco

def cadastrar_funcionario(nome, cpf, endereco):
    '''para cadastrar um novo funcionário no banco de dados'''
    conn = conectar_banco()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO Funcionarios (nome, cpf, endereco)
            VALUES (?, ?, ?)
        ''', (nome, cpf, endereco))
        conn.commit()
        print("Funcionário cadastrado com sucesso!")
        return cursor.lastrowid
    except Exception as e:
        print(f"Erro ao cadastrar funcionário: {e}")
        return None
    finally:
        conn.close()

def cadastrar_ativo_completo(nome, tipo, serie, valor, data, funcionario_id=None, especificacoes=None):
    """
    Cadastra o ativo e, caso receba especificações, 
    vincula a configuração de hardware automaticamente (1:1).
    """
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    
    try:
        # 1. Insere o Ativo
        cursor.execute('''
            INSERT INTO ativos (nome, tipo, numero_serie, valor, data_aquisicao, funcionario_id)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (nome, tipo, serie, valor, data, funcionario_id))
        
        ativo_id = cursor.lastrowid  # ID do ativo recém-criado
        
        # 2. Se for um hardware e tiver especificações, insere na tabela 'configuracao'
        if especificacoes and tipo.lower() == 'hardware':
            cursor.execute('''
                INSERT INTO configuracao (id, tipo, processador, memoria_total, armazenamento, tipo_armazenamento, tela, video)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                ativo_id,  
                especificacoes.get('tipo'),
                especificacoes.get('processador'),
                especificacoes.get('memoria_total'),
                especificacoes.get('armazenamento'),
                especificacoes.get('tipo_armazenamento'),
                especificacoes.get('tela'),
                especificacoes.get('video')
            ))
        
        conn.commit()
        print(f"Ativo '{nome}' cadastrado com sucesso (ID: {ativo_id})!")
    except Exception as e:
        print(f"Erro ao cadastrar ativo: {e}")
    finally:
        conn.close()

def deletar_ativo(ativo_id):
    """Deleta um ativo do banco. O CASCADE limpa as configurações ."""
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    try:
        cursor.execute("DELETE FROM ativos WHERE id = ?", (ativo_id,))
        conn.commit()
        return cursor.rowcount > 0  # Retorna True se deletou alguma linha
    except Exception as e:
        print(f"Erro ao deletar ativo: {e}")
        return False
    finally:
        conn.close()

def deletar_funcionario(funcionario_id):
    """Deleta um funcionário. Os ativos dele ficam sem dono"""
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    try:
        cursor.execute("DELETE FROM Funcionarios WHERE id = ?", (funcionario_id,))
        conn.commit()
        return cursor.rowcount > 0
    except Exception as e:
        print(f"Erro ao deletar funcionário: {e}")
        return False
    finally:
        conn.close()

# Adicione isso bem no final do seu funcoes_ativos.py

def listar_funcionarios():
    """Retorna uma lista de tuplas [(id, nome), (id, nome)...] para a interface"""
    conn = conectar_banco()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id, nome FROM Funcionarios ORDER BY nome")
        return cursor.fetchall()
    except Exception as e:
        print(f"Erro ao listar funcionários: {e}")
        return []
    finally:
        conn.close()

def salvar_ou_atualizar_configuracao(ativo_id, tipo, processador, memoria, armazenamento, tipo_armazenamento, tela, video):
    """Insere ou atualiza (UPSERT) a configuração de hardware de um ativo específico"""
    conn = conectar_banco()
    cursor = conn.cursor()
    try:
        # INSERT OR REPLACE funciona como um "salve ou atualize se já existir" baseado na chave primária (id)
        cursor.execute('''
            INSERT OR REPLACE INTO configuracao (id, tipo, processador, memoria_total, armazenamento, tipo_armazenamento, tela, video)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (ativo_id, tipo, processador, memoria, armazenamento, tipo_armazenamento, tela, video))
        conn.commit()
        return True
    except Exception as e:
        print(f"Erro ao salvar configuração: {e}")
        return False
    finally:
        conn.close()