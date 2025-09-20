from sqlalchemy import create_engine
engine=create_engine('postgresql://postgres:karan9630@localhost:5432/postgres')
conn=engine.connect()