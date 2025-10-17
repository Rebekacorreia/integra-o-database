import sqlite3

#Conectando no banco de dados 
conexao = sqlite3.connect('titulo.db')

#Criando cursor
cursor = conexao.cursor()

#Criando tabela
cursor.execute(
    '''
        CREATE TABLE filmes(
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            ano INTEGER NOT NULL,
            nota REAL NOT NULL
        );
    '''
)

#Fechando a cenexão
conexao.close()
print("Tabela foi criada")