import sqlite3

#conectar no banco de dados
conexao = sqlite3.connect('titulo.db')
cursor = conexao.cursor()

#Leitura de dados
dados = cursor.execute("SELECT * FROM filmes")

print(dados.fetchall())