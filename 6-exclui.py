import sqlite3

#conectando com bando de dados
conexao = sqlite3.connect('titulo.db')
cursor = conexao.cursor()

#DELETANDO dados
id = (1, 2)
cursor.execute(
    """
        DELETE FROM filmes
        WHERE ID in (?, ?)
    """,
    id
)

conexao.commit()

print("Dados excluídos com sucesso!")