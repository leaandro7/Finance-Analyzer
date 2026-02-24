from datetime import date

from infrastructure.database import Session, db, Base
from infrastructure.models import TransactionModel

session = Session()

# OBS: Não esqueça de por a chave antes do parâmetro, pois está herdando de "Base", não há garantia de ordem
test = TransactionModel(category="Mercado",description="Super compra no mercado", date=date.today(), amount=-2000)

session.add(test)
session.commit()

print("criado")
