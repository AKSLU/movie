from sqlalchemy import Column, String, Integer, Date, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import datetime

Base = declarative_base()

class Movie(Base):
    __tablename__ = 'movies'

    id = Column(Integer, primary_key=True)
    title = Column(String)
    data = Column(Date)
    autor = Column(String)

    def __repr__(self):
        return f"title: {self.title}, data: {self.data}, autor: {self.autor}"

connect = create_engine('sqlite:///example.db', echo=False)
Base.metadata.create_all(connect)

Session = sessionmaker(bind=connect)
session = Session()

f1 = Movie(title="Movie1", data=datetime.date(2021, 5, 5), autor="autor1")
f2 = Movie(title="Movie2", data=datetime.date(2020, 5, 5), autor="autor2")

session.add(f1)
session.add(f2)
session.commit()

all_movies = session.query(Movie).all()

for movie in all_movies:
    print(movie)
