from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# cria conexão com o banco SQLite
db = create_engine("sqlite:///finance.db", echo=True)

# fábrica de sessões
Session = sessionmaker(bind=db) # bind=db -> usar esta conexão de banco para executar o comando

# classe base para modelos ORM
Base = declarative_base()

# OBS:
# ORM (Object Relational Mapping) permite manipular o banco usando objetos Python.
# O bind conecta as sessões ao banco definido no engine.
# Este arquivo apenas configura o acesso ao banco.

"""
Conexão com o banco de dados:

- create_engine: define como o Python se conecta ao banco.
- Session: fábrica de sessões (conversas temporárias com o banco).
- Cada Session aberta permite ler/escrever dados até o commit().
"""