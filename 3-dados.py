import sqlite3

#conectando no banco de dados
conexao = sqlite3.connect('titulo.db')
cursor = conexao.cursor()

#Inserir dados
cursor.execute(
    """
        INSERT INTO filmes(nome, ano, nota)
        VALUES('Acompanhante Perfeita', 2025, 4.0)
    """
)

conexao.commit()
conexao.close()
print("Inserido com sucesso")