from database import db, Base

Base.metadata.create_all(bind=db)
print("Banco criado")
