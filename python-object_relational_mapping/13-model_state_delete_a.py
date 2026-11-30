#!/usr/bin/python3
"""lists all State objects that contain the letter a from the database."""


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
    states = states.filter(State.name.contains('a'))
    states = states.order_by(State.id)

    
    for state in session.query(State).filter(State.name.like('%a%')).all():
        session.delete(state)
    session.commit()
    session.close()