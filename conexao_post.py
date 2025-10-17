import psycopg2

#Criando conexao
conn = psycopg2.connect(
    database = 'db_games',
    user = 'postgres',
    password = 'rootme',
    host = 'localhost',
    port = 5432
)