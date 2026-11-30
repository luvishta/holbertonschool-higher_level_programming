#!/usr/bin/python3
""" prints the State object with the name passed as argument from the database."""


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sys import argv
from model_state import Base, State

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

    states = session.query(State)
    states = states.filter_by(name=argv[4])
    states = states.first()

    if states is None:
        print("Not found")
    else:
        print(states.id)
        session.close()
