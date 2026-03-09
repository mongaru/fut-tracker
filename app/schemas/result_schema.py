from pydantic import BaseModel
from typing import Optional


class GameResultBase(BaseModel):
    date: Optional[str]
    time: Optional[str]
    comp: Optional[str]
    round: Optional[str]
    day: Optional[str]
    venue: Optional[str]
    result: Optional[str]
    gf: Optional[int]
    ga: Optional[int]
    opponent: Optional[str]
    xg: Optional[float]
    xga: Optional[float]
    poss: Optional[float]
    attendance: Optional[int]
    captain: Optional[str]
    formation: Optional[str]
    opp_formation: Optional[str]
    referee: Optional[str]
    match_report: Optional[str]
    notes: Optional[str]
    sh: Optional[float]
    sot: Optional[float]
    dist: Optional[float]
    fk: Optional[float]
    pk: Optional[float]
    pkatt: Optional[float]
    team: Optional[str]
    season: Optional[int]


class GameResultRead(GameResultBase):
    id: int

    class Config:
        orm_mode = True
