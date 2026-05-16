import pandas as pd
from database import conectar_banco

def obter_relatorio_geral():
    """Busca o relatório completo cruzando ativos, funcionários e configurações de hardware."""
    conn = conectar_banco()
    
    # Query atualizada com duplo LEFT JOIN para trazer o Hardware junto
    query = '''
        SELECT 
            a.id AS Ativo_ID,
            a.nome AS Ativo_Nome,
            a.tipo AS Tipo,
            a.valor AS Custo,
            a.status AS Status,
            f.nome AS Responsavel,
            c.tipo AS Tipo_Equipamento,
            c.processador AS Processador,
            c.memoria_total AS RAM,
            c.armazenamento AS Armazenamento_GB,
            c.tipo_armazenamento AS Tipo_Disco
        FROM ativos AS a
        LEFT JOIN Funcionarios AS f ON a.funcionario_id = f.id
        LEFT JOIN configuracao AS c ON a.id = c.id
    '''
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def exportar_relatorio_csv():
    """Usa o Pandas para converter a base completa em uma planilha CSV legível pelo Excel."""
    try:
        df = obter_relatorio_geral()
        if df.empty:
            return "⚠️ Nenhum dado encontrado para exportar."
        
        nome_arquivo = "relatorio_ativos_completo.csv"
        # O 'utf-8-sig' garante que o Excel do Windows abra os acentos corretamente
        df.to_csv(nome_arquivo, index=False, sep=';', encoding='utf-8-sig')
        return f"💾 Planilha '{nome_arquivo}' gerada com sucesso!"
    except Exception as e:
        return f"❌ Erro ao exportar dados: {e}"