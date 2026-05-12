from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine
import datetime

Base = declarative_base()

class CryptoPrice(Base):
    __tablename__ = 'crypto_prices'

    id = Column(Integer, primary_key=True)
    coin_id = Column(String)      # e.g., 'bitcoin'
    name = Column(String)         # e.g., 'Bitcoin'
    price_usd = Column(Float)
    market_cap = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

# Database connection string 
DATABASE_URL = "postgresql://myuser:mypassword@localhost:5434/mydatabase"
engine = create_engine(DATABASE_URL)

def init_db():
    Base.metadata.create_all(engine)

if __name__ == "__main__":
    init_db()
    print("Database initialized and table created!")