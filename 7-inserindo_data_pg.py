from conexao_post import conn

cursor_obj = conn.cursor()

games = [
    ('The Last of Us II', 2020, 9.1),
   ('Vampire Castle', 1987, 9.9),
]

for game in games:
    cursor_obj.execute(
        """
            INSERT INTO games(name, year, score)
            VALUES (%s, %s, %s)
        """, game 
    )

conn.commit()
print("Sucesso, dados inseridos!")
conn.close()