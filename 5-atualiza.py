import sqlite3

#Conectando ao banco de dados
conexao = sqlite3.connect('titulo.db')
cursor = conexao.cursor()

#Atualizando dados
id=1 #posicao da linha na tabela
cursor.execute(
    """
        UPDATE filmes SET nome = ?
        WHERE id = ?
    """,
    ("Matrix", id)
)

conexao.commit()
print("Dados atualizados com sucesso!")