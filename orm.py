from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

#Definindo o banco de dados
engine = create_engine("sqlite:///banco.db", echo=True)
Base = declarative_base()

#Classe de filme
class Filme (Base):
    __tablename__= "filme"
    id = Column(Integer, primary_key=True)
    nome = Column(String, nullable= False)
    ano = Column(Integer, nullable=False)
    nota= Column(Float, nullable=False)

Base.metadata.create_all(engine)

#Inserir dados
def adiciona(nome, ano, nota):
    Session = sessionmaker(bind=engine)
    session = Session()
    filme = Filme(nome=nome, ano=ano, nota=nota)
    session.add(filme)
    session.commit()
    session.close()

#adiciona("Mario", 2022, 9.5)
#adiciona("Anaconda", 1997, 8.4)

#atualizando dados
def atualiza_dados(id, nome=None, ano=None, nota=None):
    Session= sessionmaker(bind=engine)
    session= Session()
    filme = session.query(Filme).filter_by(id=id).first()
    if filme:
        if filme is not None:
            filme.nome = nome
        if ano is not None:
            filme.ano = ano
        if nota is not None:
            filme.nota = nota
        session.commit()
    session.close()

#atualizando filme
#   atualiza_dados(1, "Os Vingadores", 2012, 5.4)


#Excluir dados
def excluir_dados(id):
    Session= sessionmaker(bind=engine)
    session= Session()
    filme = session.query(Filme).filter_by(id=id).first()
    if filme:
        session.delete(filme)
    
    session.commit()
    session.close()

excluir_dados(2)