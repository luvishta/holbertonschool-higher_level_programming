#!/usr/bin/python3
"""Python file similar to model_state.py named model_city.py"""


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sys import argv
from model_state import Base, State
from model_city import City

if __name__ == "__main__":

    username = argv[1]
    password = argv[2]
    database = argv[3]

    engine = create_engine(
        f"mysql+mysqldb://{username}:{password}@localhost:3306/{database}"
    )

    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    query = session.query(State, City)
    query = query.join(City)
    query = query.order_by(City.id)
    query = query.all()

    for state, city in query:
        print("{}: ({}) {}".format(state.name, city.id, city.name))

        session.close()
