CREATE TABLE ativos(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT NOT NULL,
tipo TEXT NOT NULL, 	--Tipo de Ativo
numero_serie TEXT UNIQUE,
valor REAL, 	--Valor de custo
data_aquisicao DATE,
status TEXT DEFAULT 'Ativo' --Ativo,Manutenção ou Baixado
);