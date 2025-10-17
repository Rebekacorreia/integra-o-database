from conexao_post import conn

cursor_obj = conn.cursor()

sql="""
    DELETE FROM games
    WHERE id = %s
    """

cursor_obj.execute(sql, (3,))

conn.commit()
print("Deletado com sucesso")

conn.close()