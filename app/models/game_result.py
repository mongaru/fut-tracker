from sqlalchemy import Column, Integer, String, Float
from .base import Base


class GameResult(Base):
    __tablename__ = "game_results"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(String)
    time = Column(String)
    comp = Column(String)
    round = Column(String)
    day = Column(String)
    venue = Column(String)
    result = Column(String)
    gf = Column(Integer)
    ga = Column(Integer)
    opponent = Column(String)
    xg = Column(Float)
    xga = Column(Float)
    poss = Column(Float)
    attendance = Column(Integer)
    captain = Column(String)
    formation = Column(String)
    opp_formation = Column(String)
    referee = Column(String)
    match_report = Column(String)
    notes = Column(String)
    sh = Column(Float)
    sot = Column(Float)
    dist = Column(Float)
    fk = Column(Float)
    pk = Column(Float)
    pkatt = Column(Float)
    team = Column(String)
    season = Column(Integer)
